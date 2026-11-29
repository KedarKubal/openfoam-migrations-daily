# LOG_PASSES.md - Generator-Verifier-Updater iterations

## Pass 1 (initial generator)
- Wrote basic case for buoyantBoussinesqSimpleFoam.
- Verifier checks:
  a) Dictionaries present: PASS
  b) BCs on all patches: FAIL (missing p_rgh fixedFluxPressure initially)
  c) Dimensions: PASS
  d) Turbulence: N/A (laminar)
  e) Steady settings: PASS (endTime=1000, residualControl)
  f) fvSchemes/fvSolution: PASS for terms
  g) Paper mapping: PASS
- Updater: added p_rgh and p fields with correct BCs; added wallHeatFlux functionObject.

## Pass 2
- Verifier re-check:
  b) BCs: PASS
  - Nu calculation in verify.py: incomplete parser
- Updater: improved verify.py to parse wallHeatFlux average and compute Nu = q*L/(alpha*DeltaT); added fieldMinMax for U_nd.

## Pass 3
- Verifier:
  All checks PASS.
- Updater: refined nu value comment with arithmetic; set residualControl tighter for T; confirmed Allrun set -e.
- Lessons from prior LOG.md (all UNVALIDATED, no RUN_FAILED/MISMATCH): avoid missing functionObjects, ensure p_rgh for buoyant solvers, match units in transportProperties.

Final case ready for CI.
