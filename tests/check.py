"""Linux integration checks. Run from the checkout with python3 tests/check.py."""
import os
import shutil
import sys
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
COMPILER = shutil.which("jbo") or sys.exit("the jbo compiler command must be on PATH")
ENV = dict(os.environ, EGL_PLATFORM="surfaceless", JBO_PACKAGE_PATH=str(ROOT.parent))


def run(source, cwd, expected):
    result = subprocess.run([COMPILER, "--run", "-"], cwd=cwd, env=ENV,
                            input=source, capture_output=True, text=True, timeout=60)
    if result.returncode or result.stdout.splitlines() != expected:
        raise RuntimeError(f"{cwd}\n{result.stdout}\n{result.stderr}")


egl = (ROOT / "tests/egl.jbo").read_text()
run(egl, ROOT, ["1", "36053", "1", "0", "255", "1", "true", "0"])
with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "examples").symlink_to(ROOT / "examples")
    run((ROOT / "tests/assets.jbo").read_text(), tmp, ["1", "true", "0", "480", "320"])
    if Path(tmp, "roundtrip.png").read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
        raise RuntimeError("invalid PNG signature")

# Replace the GLFW shell with an EGL target and deterministic input. Keep the
# demo's resource creation, draw calls and destruction in the original order.
context = egl.split("glViewport(")[0].replace("16, 16", "960, 600")
for script in sorted((ROOT / "examples").glob("*/main.jbo")):
    source = script.read_text()
    imports = source[:source.index("ready =")]
    body = source[source.index("        width ="):source.index("        glfwDestroyWindow")]
    body = body.replace("cabna glfwWindowShouldClose(win) == 0 gasnu",
                        "ro step = 0; step < 2; step += 1 gasnu")
    body = body.replace("\n        fanmo cabna.", "\n        fanmo ro.")
    body = body.replace(".resize .viewport(win, width, height).", "glViewport(0,0,960,600).")
    body = body.replace("glfwGetCursorPos(win, mx, my).", "")
    body = body.replace("glfwGetTime()", "0.5").replace("input_listen(win)", "0")
    body = body.replace("glfwJoystickPresent(0)", "0")
    body = body.replace("glfwSetWindowShouldClose(win, glfwGetKey(win, 256)).", "")
    body = re.sub(r"glfwGet(MouseButton|Key)\(win,\d+\)", "1", body)
    body = body.replace(".present(win).", "glGetError().")
    run(imports + context + body, script.parent, ["1", "36053", "0", "0"])
    print("EGL smoke test passed for", script.parent.name)

# Retain both self-contained examples' original declarations, buffers, shader
# strings and draw operations. Replace only their GLFW window with a pbuffer.
for script in sorted((ROOT / "examples/triangle").glob("triangle*.jbo")):
    source = script.read_text()
    desktop = script.name == "triangle.jbo"
    alias = "gl" if desktop else "gles2"
    setup = egl[egl.index("cpacu_sorcu egl"):egl.index("ok.\n")]
    setup = setup.replace("display = eglGetDisplay", """
bartu_fancu egl eglBindAPI u32 -> i32.
bartu_fancu egl eglCreatePbufferSurface ptr ptr ptr -> ptr.
bartu_fancu egl eglDestroySurface ptr ptr -> i32.
display = eglGetDisplay""")
    if desktop:
        setup = setup.replace("attributes, 12, 4", "attributes, 12, 8")
        setup = setup.replace("attributes, 4, 2", "attributes, 4, 3")
        setup = setup.replace("ffi_write_i32(attributes, 8, 12344).", """
ok = eglBindAPI(12450).
ffi_write_i32(attributes, 8, 12539).
ffi_write_i32(attributes, 12, 3).
ffi_write_i32(attributes, 16, 12344).""")
    setup = setup.replace("ok = eglMakeCurrent(display, null, null, ctx).", f"""
ffi_write_i32(attributes, 0, 12375).
ffi_write_i32(attributes, 4, 800).
ffi_write_i32(attributes, 8, 12374).
ffi_write_i32(attributes, 12, 600).
ffi_write_i32(attributes, 16, 12344).
surface = eglCreatePbufferSurface(display, ffi_read_ptr(config,0), attributes).
ok = eglMakeCurrent(display,surface,surface,ctx).
bartu_fancu {alias} glReadPixels i32 i32 i32 i32 u32 u32 ptr -> void.
bartu_fancu {alias} glGetError -> u32.
""")
    libs = "cpacu_sorcu glfw \"libglfw.so.3\".\n" + ("cpacu_sorcu gl \"libGL.so.1\".\n" if desktop else "")
    code = libs + source[:source.index("ok = glfwInit()")] + setup + source[source.index("glViewport(0,"):]
    code = code.replace("cabna glfwWindowShouldClose(win) == 0 gasnu", "")
    code = code.replace("glfwSwapBuffers(win).", "").replace("glfwPollEvents().", "")
    code = code.replace("fanmo cabna.", """
pixel = ffi_alloc(4).
glReadPixels(400,300,1,1,6408,5121,pixel).
ffi_read_u8(pixel,0) > 60.
ffi_read_u8(pixel,1) > 60.
ffi_read_u8(pixel,2) > 60.
glGetError().
ffi_free(pixel).
""")
    code = code[:code.index("glfwDestroyWindow(win).")] + """
ok = eglMakeCurrent(display,null,null,null).
ok = eglDestroySurface(display,surface).
ok = eglDestroyContext(display,ctx).
ok = eglTerminate(display).
"""
    result = subprocess.run([COMPILER, "--package-path", "", "--run", "-"], cwd=ROOT,
                            input=code, env=ENV, text=True, capture_output=True, timeout=30)
    if result.returncode or result.stdout.splitlines()[-4:] != ["true"] * 3 + ["0"]:
        raise RuntimeError(f"{script}\n{result.stdout}\n{result.stderr}")
    print("Triangle readback passed for", script.name)
