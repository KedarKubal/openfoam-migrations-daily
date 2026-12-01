# GVU passes for 2026-12-01

## Pass 1
- Generator wrote full case (blockMeshDict, 0/U p, schemes, Allrun with set -e).
- Verifier: a) dicts present PASS; b) BCs on all patches PASS; c) dims SI PASS; d) U=0.01 from Re=rho*U*Dh/mu=100, Dh=0.01, nu=1e-6 shown; e) endTime=500, residuals 1e-5 sane; f) fvSchemes cover div/grad/lap PASS; g) h=0.005, ER=2, Re=100 mapped to files.

## Pass 2
- Updater: added wallShearStress functionObject, fixed Allrun post step.
- Verifier re-check: all PASS.

## Pass 3
- Updater: tightened residualControl, confirmed no missing fields.
- Final: all checks PASS.
