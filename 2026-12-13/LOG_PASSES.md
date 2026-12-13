# LOG_PASSES.md

## Pass 1 (Generator)
- Created full case: blockMeshDict 100x40, simpleFoam, laminar, Couette BCs (top U=1, bottom noSlip), probes at y=0.25/0.5/0.75 near outlet.
- Allrun with set -e, function objects to postProcessing.
- verify.py for 3 Ux points vs analytical.
- Assumptions listed for pure Couette limit.

## Pass 2 (Verifier static checks)
a) Required dicts present: controlDict, fvSchemes, fvSolution, blockMeshDict, transportProperties, turbulenceProperties, 0/U, 0/p. PASS
b) Every field BC on every patch: U and p have entries for inlet/outlet/bottom/top/frontAndBack. PASS
c) Dimensions consistent: U [0 1 -1 0 0 0 0], p [0 2 -2 0 0 0 0], nu [0 2 -1 0 0 0 0]. PASS
d) Turbulence laminar (no inlet k/eps needed). PASS (N/A)
e) Steady SIMPLE, residualControl 1e-4, endTime 500 sufficient. PASS
f) fvSchemes has div(phi,U), laplacian, etc. for simpleFoam. PASS
g) Maps paper params: Fluent laminar → simpleFoam laminar, moving wall BC, analytical linear profile. PASS

No failures. Minor: inlet uniform instead of profile (develops); domain long enough.

## Pass 3 (Updater)
- No failed checks. Applied lessons from prior LOG (e.g. 2026-12-09 Poiseuille: use probes, consistent dimensions, residualControl).
- Added explicit probes, set -e in Allrun, tolerance 5% (tighter than default 10% as analytical exact).
- Self-improvement: concrete Couette not generic, not repeat of prior Poiseuille or LDC/cylinder cases.
