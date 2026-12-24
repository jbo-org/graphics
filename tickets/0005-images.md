# Support portable binary assets

Phase 5 of the graphics 1.0 plan, paired with compiler ticket 0019 (images).

Keep the library pure JBO. Cover the public API with a standalone example, reference documentation and a regression test.

## Current coverage

Byte and file helpers, RGBA uploads, Cairo PNG import and export.

## Remaining work

Support memory PNG decoding on native and WASM, texture atlases and cache eviction.

## Acceptance

Round-trip a translucent PNG and compare bytes after subregion updates and readback.
