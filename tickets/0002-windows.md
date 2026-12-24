# Unify window lifecycle, timing and events

Phase 2 of the graphics 1.0 plan, paired with compiler ticket 0016 (windows).

Keep the library pure JBO. Cover the public API with a standalone example, reference documentation and a regression test.

## Current coverage

GLFW polling, callbacks, browser canvas and timing.

## Remaining work

Exercise focus, DPI, fullscreen and resizing on desktop and WebGL. Verify clipboard, Unicode and IME composition.

## Acceptance

Hello Window resizes and closes with Escape. Input tests preserve key repeats and scroll deltas.
