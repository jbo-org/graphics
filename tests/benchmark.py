"""Measure the resident sprite workload in a surfaceless 1080p EGL target."""
from pathlib import Path
import os
import shutil
import sys
import subprocess

root = Path(__file__).resolve().parents[1]
compiler = shutil.which("jbo") or sys.exit("the jbo compiler command must be on PATH")
egl = (root / "tests/egl.jbo").read_text().split("glViewport(")[0]
sprites = (root / "examples/sprites/main.jbo").read_text()
setup = sprites[sprites.index("        batch ="):sprites.index("        cabna glfwWindow")]
# Use CLOCK_MONOTONIC through the Linux LP64 timespec ABI.
source = egl.replace("16, 16", "1920, 1080") + setup + """
cpacu_sorcu libc "libc.so.6".
bartu_fancu libc clock_gettime i32 ptr -> i32.
glGetString(7937).
glGetString(7938).
glViewport(0,0,1920,1080).
timer = ffi_alloc(16).
glUseProgram(prog).
.graphics .draw .flush(prog,batch,tex,960,600,2048).
glFinish().
ok = clock_gettime(1,timer).
start = ffi_read_i32(timer,0) + ffi_read_i32(timer,8)/1000000000.
ro frame = 0; frame < 120; frame += 1 gasnu
    glClear(16384).
    glUniform1f(clockloc,frame/60).
    .graphics .draw .flush(prog,batch,tex,960,600,2048).
fanmo ro.
glFinish().
ok = clock_gettime(1,timer).
endtime = ffi_read_i32(timer,0) + ffi_read_i32(timer,8)/1000000000.
120 / (endtime - start).
glGetError().
ffi_free(timer).
.graphics .buffer .destroy(batch).
.graphics .texture .destroy(tex).
.graphics .render .destroy(fb).
.graphics .texture .destroy(target_texture).
ffi_free(attributes).
ffi_free(config).
ffi_free(num).
glDeleteProgram(prog).
ok = eglMakeCurrent(display,null,null,null).
ok = eglDestroyContext(display,ctx).
ok = eglTerminate(display).
"""
result = subprocess.run([compiler, "--package-path", root.parent, "--run", "-"],
                        input=source, text=True, env=dict(os.environ, EGL_PLATFORM="surfaceless"),
                        check=True, stdout=subprocess.PIPE, timeout=120)
ok, status, renderer, version, fps, error = result.stdout.splitlines()
if (ok, status, error) != ("1", "36053", "0"):
    raise RuntimeError(result.stdout)
print(renderer, version, f"{float(fps):.2f} FPS", sep="\n")
