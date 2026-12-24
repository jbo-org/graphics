# Qualify Linux, EGL and WebGL

Phase 11 of the graphics 1.0 plan, paired with compiler ticket 0025 (performance).

Keep the library pure JBO. Cover the public API with a standalone example, reference documentation and a regression test.

## Current coverage

Surfaceless EGL readback and standalone examples.

## Remaining work

Record CPU, GPU, driver, interpreter overhead, memory, frame times and draw calls at 1080p. Test context restoration and repeat in a real browser.

## Acceptance

Sustain 60 FPS on named desktop hardware, publish separate browser results and document public APIs.
