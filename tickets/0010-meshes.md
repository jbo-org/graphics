# Render and pick 3D geometry

Phase 10 of the graphics 1.0 plan, paired with compiler ticket 0024 (meshes).

Keep the library pure JBO. Cover the public API with a standalone example, reference documentation and a regression test.

## Current coverage

Cube, normals, textured lighting and a movable view.

## Remaining work

Add indexed layouts, other primitives, material parameters, bounds and picking.

## Acceptance

Verify depth, lighting, ray selection and a subsequent UI pass in Mixed Rendering.
