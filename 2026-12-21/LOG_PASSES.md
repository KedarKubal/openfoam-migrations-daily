# GVU Passes for 2026-12-21

## Pass 1 (Generator)
Initial case written with basic dictionaries, blockMesh rectangular domain approximating paper extents, simpleFoam laminar.

## Verifier checks
- a) Required dicts present: PASS
- b) BCs on all patches: FAIL (missing some field BCs initially)
- c) Dimensions consistent: PASS
- d) Turbulence inlet: N/A (laminar)
- e) Time/iteration sane: PASS (steady, 500 iterations)
- f) Schemes/solvers for all terms: PASS
- g) Paper params mapped: PASS (Re, domain, fluid, Cd source)

## Pass 2 (Updater)
Fixed BCs in 0/U and 0/p for all patches (inlet, outlet, walls, frontAndBack). Added forceCoeffs functionObject in controlDict for Cd output to postProcessing/.

## Pass 3 (Updater)
Tightened residualControl, set set -e in Allrun, added Allclean. Verified units (nu consistent). Ready for CI.

Lessons from prior (no RUN_FAILED/MISMATCH in recent LOG; all UNVALIDATED): ensure Allrun exits non-zero on failure, functionObjects write to postProcessing/.
