# The JBO Graphics Interface

See the [graphics package guide](docs/graphics.md) for standalone projects, dependencies, public interfaces and headless tests.

**100% pure JBO (Lojban)** cross-platform OpenGL interface — **zero C files** in this repository.

Calls `libglfw.so.3` and `libGL.so.1` / `libGLESv2.so.2` directly via `compiler` FFI (`cpacu_sorcu` + `bartu_fancu`), targeting the common programmable subset across:

- **Desktop** (Linux/macOS/Windows) — GLFW3 + OpenGL 3.3 Core
- **Android / Linux** — OpenGL ES 2.0 / EGL
- **Browser** — WebGL 1.0 (GLSL ES 1.00) via `compiler` Emscripten static shims

See [docs/spec.md](docs/spec.md) for the exact subset rules and excluded features.

## Layout

- [jbo.package.json](jbo.package.json) — `compiler` package manifest (`github.com/jbo-org/graphics`, pure JBO outputs).
- [jbo/graphics.jbo](jbo/graphics.jbo) — Constants, structs, direct `gl` FFI bindings, and pure JBO buffer/shader helpers.
- [jbo/math.jbo](jbo/math.jbo) — Vector structs (`.vec2`, `.vec3`, `.vec4`) and operator overloads.
- [jbo/scene.jbo](jbo/scene.jbo) — High-level `.window`, `.shader .program`, `.geometry`, `.camera`, and `.renderable` structs & methods.
- [examples/triangle/triangle.jbo](examples/triangle/triangle.jbo) — Pure JBO GLFW3 + OpenGL 3.3 Core triangle app.
- [examples/triangle/triangle_gles2.jbo](examples/triangle/triangle_gles2.jbo) — Pure JBO GLFW3 + OpenGL ES 2.0 / EGL triangle app.

## Validate & Run

```sh
jbo validate
jbo --run examples/triangle/triangle.jbo
jbo --run examples/triangle/triangle_gles2.jbo
```

> **Requires** a `jbo` compiler that provides `ffi_write_str`, `ffi_write_ptr`/`ffi_read_ptr` (for direct `glShaderSource`) and the built-in Emscripten WebGL `gl`/`gles2` static shims.
