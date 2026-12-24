# Changes

## 0.0.1 and follow-up (this project)

### Verified (Linux x64, headless EGL and direct window run)
- `tests/check.py` passes, including triangle readback for `triangle.jbo` and `triangle_gles2.jbo`.
- Both triangles open a window and run when launched directly.
- Cross-target builds and the CI workflow are **not yet verified**. A local `-S -t windows-x64` compile did not finish within 15 s.

### Fixes
- `examples/triangle/*.jbo`: removed the duplicate `cpacu_sorcu` declarations (`glfw`, `gl`) that the package already loads. They caused "library alias already loaded".
- `tests/check.py`: supplies the library declarations itself when it splices the triangle examples.

### Version and rename
- `jbo.package.json`: version `0.3.0` -> `0.0.1`; name `graphics`; description begins "The JBO Graphics Interface".
- Package coordinate: `github.com/SamSoupSauce/jbogl` -> `github.com/jbo-org/graphics`.
- `jbo/jbogl.jbo` -> `jbo/graphics.jbo`; namespace `.jbogl` -> `.graphics`.
- Title "The JBO Graphics Interface" in README, docs and manifest.
- Git remote -> `git@github.com:jbo-org/graphics.git`.
- Not renamed: `JBOGL_*` constants and `jbogl_*` identifiers.

### Compiler references
- All `jbocc` mentions are now "the compiler"; commands call `jbo` from `PATH`.
- Tests no longer use `JBOCC` or `../jbocc/build/jbocc`; they use `shutil.which("jbo")` and exit if it is missing.
- Tickets now say "paired with compiler ticket NNNN".
- README and docs list the required compiler features, instead of linking into a sibling checkout.

### CI (`.github/workflows/ci.yml`)
- Job `test-linux`: builds `jbo-org/compiler`, installs it as `jbo`, runs `tests/check.py`.
- Job `build`: cross-compiles both triangles for Win64, WinARM, Mac64, MacARM, Lin64, LinARM, And32 (`android-x86`), And64 (`android-x64`), AndARM32 (`android-armv7`), AndARM64 (`android-arm64`) and WebASM (`--wasm`).
- Android and WebASM are build-only. The Android runtime is not implemented (ticket 0012).

## Expected changes in `../compiler` (formerly `jbocc`, now `compiler`; executable `jbo`)

Nothing in `../compiler` was changed for this project. This project assumes:

1. **Repository:** `jbo-org/jbocc` -> `jbo-org/compiler`. CI checks out `jbo-org/compiler`.
2. **Executable:** a single `jbo` command on `PATH`, built at `build/jbo`. CI also accepts `build/jbocc`.
3. **Flags** (as of `jbocc`; unchanged so far):
   - `--run FILE` or `--run -` for stdin
   - `--package-path DIR` and the `JBO_PACKAGE_PATH` environment variable
   - `-c -t TARGET -o OUT`
   - `--wasm=OUT`
   - Subcommands used in docs: `jbo run NAME` and `jbo validate`. If the CLI changes, update `docs/graphics.md`, `README.md`, `tests/*.py` and `ci.yml`.
4. **Targets:** `windows-x64`, `windows-arm64`, `macos-x64`, `macos-arm64`, `linux-x64`, `linux-arm64`, `android-x86`, `android-x64`, `android-armv7`, `android-arm64`.
5. **Package resolution:** `JBO_PACKAGE_PATH` is a parent directory holding a checkout named after the package (`graphics/`). Coordinates are `github.com/jbo-org/graphics`.
6. **Features required:** `ffi_write_str`, `ffi_write_ptr`/`ffi_read_ptr`, the built-in Emscripten WebGL `gl`/`gles2` static shims, and the input ABI (`jbo_input` "builtin" library).
7. **Cross-compiling `-S`/`-c` for a non-host target should finish promptly.** Currently it did not in a 15 s test.
8. **Cleanup in the compiler's own tree** (not done by me):
   - Drop the references to `jbogl` in `docs/language.md`, `src/ffi_web_glfw.c`, `tests/test-pkg.c`, `tests/test-ffi-jbo.sh`, and tickets 0011, 0013, 0019 and 0021.
   - Rework `tests/web-graphics.py`. It depended on the sibling checkout, and I deleted it by accident (untracked, unrecoverable). Restore it from backup first.
   - The compiler should not depend on this project at all.
