# LOG_PASSES.md

## Pass 1
- Generator: basic pimpleFoam case, blockMesh around square, forces FO.
- Verifier:
  a) dicts: PASS
  b) BCs all patches: FAIL (missing slip on sides initially)
  c) dimensions: PASS
  d) turbulence inlet: N/A laminar
  e) time-step: PASS (Co~0.5)
  f) schemes/solution: PASS
  g) mapping: PASS
- Updater: added slip BCs, corrected p outlet.

## Pass 2
- Verifier: BCs PASS; forceCoeffs missing in controlDict.
- Updater: added forceCoeffs functionObject with correct Aref, lRef; tightened residualControl.

## Pass 3
- All checks PASS.
- Updater: documented arithmetic for nu=U*D/Re=0.01; confirmed Allrun set -e and postProcessing write.
- Lessons applied from prior (UNVALIDATED days): include functionObjects for quantities, match BC types exactly, consistent units in transportProperties.

Final case ready.
