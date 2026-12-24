# graphics Cross-Platform Subset Specification

`graphics` defines the **lowest-common-denominator programmable OpenGL subset** that runs with identical semantics on:

| Platform | Underlying API | Baseline Version |
|---|---|---|
| Browser | WebGL | WebGL 1.0 (GLSL ES 1.00) |
| Desktop (Windows, Linux, macOS) | OpenGL | OpenGL 3.3 Core (macOS max supported family) |
| Android | OpenGL ES | OpenGL ES 2.0 (API 8+) |

## Included Features

- **Programmable pipeline**: vertex & fragment shaders, program linking, attributes, uniforms (`1i`, `1f`, `2f`, `3f`, `4f`, `mat4` column-major with `transpose = 0`).
- **Buffers**: `ARRAY_BUFFER`, `ELEMENT_ARRAY_BUFFER`, `STATIC_DRAW`, `DYNAMIC_DRAW`, `STREAM_DRAW`, full upload and sub-data updates.
- **Draw calls**: `draw_arrays` and `draw_elements` with `UNSIGNED_BYTE` or `UNSIGNED_SHORT` indices.
- **Primitives**: `POINTS`, `LINES`, `LINE_STRIP`, `TRIANGLES`, `TRIANGLE_STRIP`, `TRIANGLE_FAN`.
- **State**: viewport, scissor, clear color/mask, blend (`SRC_ALPHA`, `ONE_MINUS_SRC_ALPHA`, `ONE`, `ZERO`, etc.), cull face (`FRONT`, `BACK`), depth test (`LESS`, `LEQUAL`, `EQUAL`, `ALWAYS`), depth write mask.
- **2D textures**: `RGBA`, `RGB`, `ALPHA` with `UNSIGNED_BYTE` pixels, `NEAREST`/`LINEAR` filtering, `CLAMP_TO_EDGE`/`REPEAT`/`MIRRORED_REPEAT` wrap modes, mipmap generation for power-of-two textures.
- **Offscreen framebuffers**: single color attachment (`texture_2d`).

## Intentionally Excluded (Not Portable Across All 3)

| Feature | Reason |
|---|---|
| Fixed-function pipeline (`glBegin`/`glEnd`, matrix stack) | Removed in WebGL 1, ES 2, and OpenGL 3.3 Core |
| Geometry, tessellation, and compute shaders | Absent in WebGL 1/2, ES 2, and macOS OpenGL 4.1 |
| Public VAO API | Absent in core WebGL 1 and ES 2 (managed internally on Desktop Core) |
| `UNSIGNED_INT` element indices | Requires extension in WebGL 1 and ES 2 |
| `transpose = 1` in `uniform_mat4` | Disallowed in WebGL 1 and ES 2 |
| 3D textures, texture arrays, multisample renderbuffers | Absent in WebGL 1 and ES 2 |
| Multiple render targets (MRT) / floating-point FBOs | Extension-only in WebGL 1 and ES 2 |

## Portable Shader Rules

Write shaders targeting **GLSL ES 1.00** semantics:

- Use `attribute` and `varying` in vertex shaders; `varying` and `gl_FragColor` in fragment shaders.
- Declare `precision mediump float;` only via `graphics` (or rely on `jbogl_shader_source` adapting headers automatically per backend).
- On Desktop OpenGL 3.3 Core, `jbogl_shader_source` automatically rewrites:
  - Vertex: `attribute` → `in`, `varying` → `out`, strips `precision` qualifiers, prepends `#version 330 core`.
  - Fragment: `varying` → `in`, `gl_FragColor` → `jbogl_frag_color` with `out vec4 jbogl_frag_color;`, strips `precision` qualifiers, prepends `#version 330 core`.
- On WebGL 1.0 / OpenGL ES 2.0, `jbogl_shader_source` ensures `precision mediump float;` is present in fragment shaders.

## Coordinate & Texture Rules

- Clip-space NDC is `[-1, 1]` on X, Y, Z across all three platforms.
- Matrices passed to `uniform_mat4` are **column-major** 16-float arrays.
- For WebGL 1 compatibility, non-power-of-two (NPOT) textures must use `CLAMP_TO_EDGE` and non-mipmapped filtering (`NEAREST` or `LINEAR`).

## Note on Current `compiler` Compilation Model

As of `compiler` v0.8.0, `compiler` compile-time folds `fancu`/expression bodies and its `--wasm` target emits precomputed UTF-8 output via `env.write`. The `jbo/graphics.jbo` package defines the typed Lojban API (`girzu .graphics.`, `stura`, `fancu`, constants, and math structs) matching `include/graphics.h`, while the C backends execute live GL calls today.
