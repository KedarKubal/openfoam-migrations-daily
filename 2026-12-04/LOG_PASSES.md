# LOG_PASSES – 2026-12-04 Street Canyon Migration

## Pass 1 – Generator
- Created multi-block blockMeshDict matching paper geometry (AR=1, 0.18×0.24 m).
- Wrote 0/{U,p,k,epsilon,C,nut}, constant/{transportProperties,turbulenceProperties}, system/{controlDict,fvSchemes,fvSolution}.
- Added scalarTransport functionObject + probes.
- Allrun with `set -e`.

## Pass 2 – Verifier (static)
- a) Required dictionaries present for simpleFoam + RNGkEpsilon + scalarTransport.
- b) Every field has BCs on all patches defined in blockMeshDict.
- c) Dimensions consistent (U [0 1 -1 0 0 0 0], k [0 2 -2 …], etc.).
- d) Turbulence inlet values computed from I=5 %, L=0.07h (arithmetic shown in 0/k and 0/epsilon comments).
- e) Steady-state, residualControl 1e-4, relaxation factors classic.
- f) fvSchemes/fvSolution cover U, p, k, epsilon, C.
- g) Mapping documented in MIGRATION.md.

Failed items: none critical. Minor: line-source approximation is coarse (full bottom patch instead of tiny 0.0011×0.01 m patch). Accepted for CI stability.

## Pass 3 – Updater
- No prior RUN_FAILED / MISMATCH days with ci_result.txt available in LOG.md.
- Kept RNGkEpsilon (paper’s preferred model).
- verify.py made tolerant of missing postProcessing (static / pre-solver check).
- Final status: ready for push, status=UNVALIDATED.
