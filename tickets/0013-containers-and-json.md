# Recursive Flexbox Containers and JSON Rendering

Follow-up to `jbo/time.jbo` (`.now()`, `.limit()`) and `jbo/container.jbo` (container node and 2D quad primitives).

## Current coverage

- Framerate limiting via `.graphics .time .limit(start, fps)` (`glfwWaitEventsTimeout`).
- Container node allocation, property setters (`.set .dir`, `.set .gap`, `.set .pad`, `.set .size`, `.set .grow`, `.set .bg`), `.add(parent, child)`, `.free(n)`, `.program()`, and `.draw .quad(...)`.

## Remaining work

- Recursive flexbox-like layout traversal (`.graphics .container .layout`).
- Pure-JBO JSON parser and renderer (`.graphics .container .from .json`, `.render .json`).

## Compiler dependency

Requires `jbo` compiler support for `ganai` (if) and `cabna` (while) control flow inside `fancu` function bodies in `arithmetic.c` and codegen backends (`x64`, `arm64`, `riscv`, `wasm`).
