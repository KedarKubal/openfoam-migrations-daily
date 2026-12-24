# GVU passes for 2026-12-24

## Pass 1 (Generator)
- Wrote complete case: 0/{U,p_rgh,T}, constant/{transportProperties,turbulenceProperties,g}, system/{controlDict,fvSchemes,fvSolution,blockMeshDict}, Allrun/Allclean.
- Allrun uses set -e and RunFunctions.
- Function objects for wallHeatFlux, wallShearStress, probes.
- verify.py skeleton reading reference_values.csv.

## Verifier checks (static)
a) Required dicts present for buoyantBoussinesqSimpleFoam: YES
b) Every field has BC on every patch: YES (symmetryPlane, empty, wall, patch)
c) Dimensions consistent: YES (nu [0 2 -1], T [0 0 0 1], etc.)
d) No turbulence inlet (laminar): N/A
e) Steady residualControl 1e-4, 500 iters: sane for laminar
f) fvSchemes/fvSolution cover div(phi,U), div(phi,T), laplacian: YES
g) Paper params mapped: U=1.5, Twall=400, nu from μ/ρ, domain 2m x 0.4m, laminar: YES

## Updater
No failed checks. Minor: added purgeWrite, fixed residualControl.

## Pass 2
- Confirmed Allrun exits non-zero on solver failure via set -e.
- Added explicit mkdir postProcessing.
- No changes needed.

## Pass 3
- Reviewed vs prior LOG (no RUN_FAILED/MISMATCH with ci_result available).
- Case is concrete (specific Re, temperatures, plate length from paper), not generic.
- Not a repeat of prior lid-driven/BFS/cylinder cases.
- Final.
