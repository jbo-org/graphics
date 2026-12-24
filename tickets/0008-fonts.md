# Shape and render text

Phase 8 of the graphics 1.0 plan, paired with compiler ticket 0022 (fonts).

Keep the library pure JBO. Cover the public API with a standalone example, reference documentation and a regression test.

## Current coverage

PangoCairo layout, UTF-8, bidi, metrics and hit-testing bindings on Linux.

## Remaining work

Add font memory loading, dynamic glyph atlases, fallback, and WASM typography dependencies.

## Acceptance

Compare Arabic, Hebrew and ligature layout, line breaks and caret positions in Typography Gallery.
