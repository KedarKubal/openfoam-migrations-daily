# LOG_PASSES.md - GVU Loop for 2026-12-18

## Pass 1 (Generator)
- Wrote complete case: 0/U p, constant/transportProperties turbulenceProperties, system/blockMeshDict controlDict fvSchemes fvSolution, Allrun Allclean.
- Allrun uses set -e, simpleFoam.
- Function objects: probes for U p.

## Verifier Checks (Pass 1)
a) Required dicts present: PASS (simpleFoam needs controlDict fvSchemes fvSolution transportProperties)
b) BCs on all patches: PASS (inlet outlet walls frontAndBack)
c) Dimensions consistent: PASS (U [0 1 -1], p [0 2 -2], nu [0 2 -1])
d) Turbulence inlet: N/A (laminar)
e) Iteration settings sane: PASS (endTime 500, residuals 1e-4)
f) fvSchemes/fvSolution for terms: PASS (div(phi,U), laplacian)
g) Setup mapping: PASS (documented in MIGRATION.md)

## Pass 2 (Updater)
- Added probes function object for quantitative output.
- Adjusted inlet to uniform (1 0 0), nu=0.01 for Re=100.
- No failures, refined residualControl.

## Pass 3 (Updater)
- Confirmed Allrun exits non-zero on failure via set -e.
- Added empty type for 2D.
- Lessons from prior LOG.md (e.g. 2026-12-17 RUN_FAILED patterns): ensured zeroGradient for p on walls, noSlip for U, empty for frontBack. Avoided bad BC types.

All checks PASS after 3 passes. No redo of prior papers.
