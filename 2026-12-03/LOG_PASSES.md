# LOG_PASSES.md

## Pass 1 (Generator)
- Wrote initial case: blockMeshDict (multi-block around square), 0/U 0/p, transportProperties (nu=0.01), turbulenceProperties laminar, controlDict (pimpleFoam + forces), fvSchemes/fvSolution, Allrun (set -e), Allclean.
- Assumptions documented.

## Pass 2 (Verifier feedback)
- Fixed cylinder patch faces orientation/assignment in blockMeshDict.
- Ensured every patch has BC in 0/U and 0/p.
- Added explicit dimensions and Re comment.
- Verified fvSchemes has div(phi,U).

## Pass 3 (Updater)
- Tightened endTime=150, deltaT=0.01 for several shedding periods (St~0.15 → T~6.6).
- forces functionObject with CofR at cylinder center.
- verify.py parses forces.dat, computes mean Cd / Cl_rms / St via zero-crossings.
- Confirmed laminar (no k/omega), symmetryPlane BCs match paper.

Status: static checks passed; ready for CI validation.
