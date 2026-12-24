# Qualify Android, Windows and macOS

Phase 12 of the graphics 1.0 plan, paired with compiler ticket 0026 (platforms).

Keep the library pure JBO. Cover the public API with a standalone example, reference documentation and a regression test.

## Current coverage

No physical device results yet.

## Remaining work

Implement native Android lifecycle/input and platform library selection. Exercise real devices and record OS, driver and hardware.

## Acceptance

All eight demos and both original triangles pass the per-platform matrix with documented exceptions.
