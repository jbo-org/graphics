# Using the graphics package

This is a development build. The tested environment is Linux with libffi,
GLFW 3, Mesa GL dispatch and EGL. The optional assets output uses Cairo,
PangoCairo, GObject and librsvg. Install the runtime libraries for the
outputs you import. All graphics code in this checkout is JBO.

From this checkout, with the two repositories side by side, run

```sh
export JBOCC="$(realpath ../jbocc/build/jbocc)"
export JBO_PACKAGE_PATH="$(realpath ..)"
(cd examples/hello && "$JBOCC" run hello)
(cd examples/svg && "$JBOCC" --run main.jbo)
python3 tests/check.py
python3 tests/benchmark.py
```

For each standalone project, run from its own directory so relative assets
resolve. The original self-contained triangles still declare their bindings.
Run those with `JBO_PACKAGE_PATH` unset.

| Project | Interaction |
|---|---|
| hello | Resize the desktop OpenGL window and press Escape to quit |
| input | Move and click the mouse, press Space or move the first joystick axis |
| paint | Drag the circle or hold the right button and move horizontally to resize |
| sprites | Watch 2,048 animated sprites drawn with a single resident buffer |
| typography | View multilingual Pango text using installed fonts |
| svg | Click the peak's bounding rectangle and watch the sun orbit |
| gallery | Move the pointer to rotate a textured, lit cube and shift the view |
| mixed | View the same scene with a transparent text overlay |

The demos other than hello request a GLFW EGL/GLES2 context. They use a
960×600 logical canvas. Pointer interaction assumes the initial window size.
The generated shaders target GLSL ES 1.00. A desktop Core program should
bind a VAO and supply compatible GLSL 330 shaders.

## Imports and ownership

```jbo
sarcu_girzu github.com/SamSoupSauce/jbogl.
pilno .jbogl .window.
```

Add `sarcu_girzu github.com/SamSoupSauce/jbogl assets.` for Linux typography,
PNG and SVG or `sarcu_girzu github.com/SamSoupSauce/jbogl desktop.` for
native monitor, cursor, clipboard, joystick and VAO bindings. The latter
requires the main import. Use the names in the JBO source directly for
low-level GL and GLFW calls. The compiler documentation describes the
32-byte event layout and import search path.

| Public API under .jbogl | Contract |
|---|---|
| .window .open(w,h,title), .window .open .es(w,h,title) | Call glfwInit first, check the returned pointer, make it current, then destroy it before glfwTerminate |
| .window .resize .viewport(win,w,h), .window .present(win) | Supply two four-byte output buffers. Present swaps and polls |
| .time .elapsed(start) | Seconds since a previous glfwGetTime sample |
| .input .pressed(old,new), .input .released(old,new) | Binary transitions for 0/1 polling. Use input_listen and input_next for queued events |
| .texture .create(w,h,pixels), .texture .update(id,x,y,w,h,pixels) | Tightly packed RGBA8, linear filtering, clamped edges. Null creation data reserves storage. Call .texture .destroy(id) |
| .render .target(tex), .render .read(w,h,pixels) | Creates and binds an FBO. Check glCheckFramebufferStatus(36160). Read bottom-up RGBA8 into 4×w×h bytes. Release FBO and texture separately |
| .buffer .create(), .buffer .upload(id,size,data,usage), .buffer .destroy(id) | Array buffer with byte size. Upload copies client memory |
| .shader .compile(kind,source), .shader .link(vs,fs) | Check .shader .compile .ok and .program .link .ok. Link deletes both shader objects. Delete the program with glDeleteProgram |
| .draw .sprite(data,index,x,y,w,h,u,v,duv,dv) | Write six vertices at 96×index bytes using top-left pixels and normalized UVs |
| .draw .program(), .draw .animated(), .draw .surface() | Create a normal, animated or little-endian Cairo sampling program |
| .draw .flush(prog,vbo,tex,w,h,count) | Draw an uploaded batch of count sprites in order. Caller owns capacity and blend state |
| .camera .perspective(out,focal,aspect,near,far), .camera .ortho(out,w,h,near,far), .camera .translate(out,x,y,z) | Write 64-byte column-major matrices. Use positive distinct clipping distances, focal = cot(vertical FOV / 2) and a right-handed view looking down negative Z |
| .mesh .cube(data), .mesh .program(), .mesh .draw(prog,vbo,tex,projection,view,angle,count) | 36 vertices in 1,152 bytes with position, normal and UV. Angle in radians. Draw enables depth/culling and disables both on exit |
| .image .surface(w,h), .image .pixels(surface) | Cairo ARGB32, premultiplied. Pixel pointer is borrowed. Use ONE and ONE_MINUS_SRC_ALPHA for .draw .surface. Destroy the context then surface |
| .font .layout(cr,description,text,width), .font .draw(cr,layout,x,y) | UTF-8 Pango layout, width in pixels. Release with g_object_unref |
| .svg .load(path), .svg .viewport(x,y,w,h) | Check for null on load. Render with rsvg_handle_render_document or rsvg_handle_render_layer. Release document with g_object_unref and rectangle with ffi_free |

Drawing leaves the current shader, texture, array buffer and active texture
unit changed. Restore application state explicitly. Cairo handles PNG import
and export. SVG data is passed to librsvg without a base URI or script
engine. The SVG demo uses layer bounds, not geometric path selection.

## Verification and remaining work

The Linux check uses Mesa surfaceless EGL, reads back sprite and mesh pixels,
round-trips PNG, checks a multilingual baseline, and exercises two frames
of each example with a substituted headless context and simulated input.
The benchmark measures 120 offscreen frames at 1920×1080 after one warmup,
including final GPU synchronization. It excludes startup, upload and presentation.
Use the reported renderer and version when comparing runs. It assumes Linux
LP64 with little-endian timespec fields.

The browser shim supports the core package with mounted sources. Native asset
outputs do not yet have WebAssembly equivalents. Full state restoration,
automatic batching, editable SVG trees, glyph atlases, gesture recognition
and physical platform qualification are tracked in tickets 0001–0012.

With a display available, run `python3 tests/windows.py` for two frames
through real invisible GLFW windows. The EGL checks also run the original
triangles with pbuffer surfaces and test their center pixels. For WebGL,
run the following in the compiler checkout and open the generated
`build-web/graphics.html` locally in a WebGL-enabled browser.

```sh
bash scripts/build_wasm.sh build-web
python3 tests/web-graphics.py build-web ../jbogl
```

The browser test mounts package files in memory and checks the same
framebuffer, shader link and sprite and mesh pixel results as EGL.
