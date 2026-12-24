# Batch drawing and sprites

Phase 7 of the graphics 1.0 plan, paired with compiler ticket 0021 (sprites).

Keep the library pure JBO. Cover the public API with a standalone example, reference documentation and a regression test.

## Current coverage

Explicit quad batches and a shader-animated 2048-sprite demo.

## Remaining work

Implement automatic flush, clipping, transforms, nine-slice and portable shape paths.

## Acceptance

Check draw order across texture changes and measure draw calls on the 1080p workload.
