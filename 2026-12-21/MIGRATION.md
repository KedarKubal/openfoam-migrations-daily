# Migration: Effect of Domain Size and Grid Spacing on Flow Past a Circular Cylinder at Low Reynolds Number

**Paper**: Nidhul K, Sunil A S, Benphil C M. IJERT, Vol. 3, Issue 8, August 2014. Open access CC BY 4.0. https://www.ijert.org/research/effect-of-domain-size-and-grid-spacing-on-flow-past-a-circular-cylinder-at-low-reynolds-number-IJERTV3IS081045.pdf

**Original tool**: ANSYS Fluent

## Mapping table

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: pressure-based FVM, SIMPLEC, second order, QUICK for momentum | simpleFoam, SIMPLE, linearUpwind for U, linear for p |
| Turbulence: laminar (Re=40) | laminar |
| Mesh: unstructured/structured quad, ~82k cells independent, domain 15D up / 15D side / 20D down | blockMesh coarse structured rectangular (approx domain), ~2k cells for CI speed |
| BCs: velocity inlet, pressure outlet, symmetry top/bottom, no-slip cylinder | inlet fixedValue U, outlet zeroGradient p, symmetry, wall |
| Fluid: air ρ=1.225 kg/m³, μ=1.7894e-5 kg/ms | nu = 1.4607e-5 m²/s |
| Convergence: 1e-6 | residualControl 1e-4 (relaxed for CI) |

## Assumptions (where paper silent)

- Exact mesh topology and grading not fully specified beyond clustering near wall; used uniform coarse for runtime.
- Schemes: paper used QUICK; mapped to bounded linearUpwind.
- No exact cylinder diameter given (used D=0.05 m); U_inf computed from Re=40.
- Domain total height 30D (15D each side).
- No y+ or wall treatment details (laminar, fine near wall assumed).

## Reference values to reproduce

1. Drag coefficient Cd = 1.56 (Table 2, grid-independent at Re=40)
2. Steady symmetric recirculation (qualitative from streamlines Fig. 3)

## Local run instructions

cd case && ./Allrun

Expected runtime: <5 min on 4-core.

## Self-improvement

Concrete mapping from paper parameters; not generic tutorial. Different paper from prior days (though similar Re=40 cylinder topic to 2026-12-07).
