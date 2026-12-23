# GVU Passes 2026-12-23

## Pass 1
- Generator: initial case written (pimpleFoam laminar, blockMesh, forces FO).
- Verifier: a) dicts present PASS; b) BCs on all patches PASS; c) dimensions PASS; d) no turbulence inlet (laminar) PASS; e) Co/dt sane PASS; f) fvSchemes/Solution complete PASS; g) paper params mapped PASS.
- Updater: none.

## Pass 2
- Verifier re-check: force functionObject path and laminar flag confirmed.
- Updater: added probes for wake velocity to aid St estimation.

## Pass 3
- Verifier: runtime settings adjusted (endTime=50, writeControl timeStep).
- Updater: final polish for CI (Allrun set -e, postProcessing output).

Lessons from prior UNVALIDATED: explicit laminar, set -e, consistent FO paths, coarse mesh.
