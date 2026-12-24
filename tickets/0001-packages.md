# Resolve external library sources and release runtime resources

Phase 1 of the graphics 1.0 plan, paired with compiler ticket 0015 (packages).

Keep the library pure JBO. Cover the public API with a standalone example, reference documentation and a regression test.

## Current coverage

Local package roots, named outputs, pointer returns and dynamic interning.

## Remaining work

Load a pinned transitive dependency from the package cache and detect cycles. Stress repeated load and teardown under a leak checker.

## Acceptance

A separate project imports the package twice and runs without duplicate declarations.
