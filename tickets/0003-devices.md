# Extend advanced input

Phase 3 of the graphics 1.0 plan, paired with compiler ticket 0017 (devices).

Keep the library pure JBO. Cover the public API with a standalone example, reference documentation and a regression test.

## Current coverage

Web touch events with cancellation and native joystick polling.

## Remaining work

Implement pressure, pen, action maps, gesture recognition and normalized gamepad dead zones. Test unplug and focus loss.

## Acceptance

Input Inspector tracks simultaneous contacts, axis movement and hot-plug events.
