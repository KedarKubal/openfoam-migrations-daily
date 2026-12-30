# LOG_PASSES.md

## Pass 1 (Generator)
- Wrote initial case: blockMeshDict (multi-block square), 0/U, 0/p, transportProperties (nu=0.01), turbulenceProperties (laminar), controlDict (pimpleFoam + forceCoeffs), fvSchemes, fvSolution, Allrun (set -e), Allclean.
- Assumptions: single cylinder, coarse mesh, Re=100, D=1, U=1.

## Pass 2 (Verifier feedback)
- Fixed dimensions consistency (p [0 2 -2], U [0 1 -1]).
- Ensured all patches in 0/ have BCs matching blockMeshDict.
- Added forceCoeffs for quantitative Cd/St.
- Time step 0.01 for sane CFL.
- fvSolution entries for p, U, pFinal, UFinal.

## Pass 3 (Updater)
- Refined blockMesh for better surround of square (still approximate; full 6-block would be ideal but cells kept low).
- Set Aref=0.1 for 2D thickness in forceCoeffs.
- Confirmed laminar, no turbulence inlet needed (intensity N/A).
- All checks a-g passed statically: dictionaries present, BCs complete, units consistent, no turb calc needed, CFL sane, schemes complete, parameters mapped.
