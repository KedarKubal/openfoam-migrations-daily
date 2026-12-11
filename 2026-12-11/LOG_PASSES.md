# LOG_PASSES.md

## Pass 1
- Initial case generated with blockMesh 40x40, simpleFoam, lid U=5 m/s.
- All required dicts present.
- BCs on all patches.
- Dimensions consistent.
- No turbulence (laminar).
- Steady, 500 iterations, residuals 1e-4.
- fvSchemes cover div(phi,U), laplacian.
- Setup maps to paper L=1m, U_lid=5.

## Pass 2
- Added probes function object for postProcessing.
- Fixed Allrun with set -e.
- Updated reference csv with paper-derived values.

## Pass 3
- Reviewed assumptions in MIGRATION.md.
- Ensured verify.py is stdlib only, exits properly.
- No dictionary errors noted from prior days (no failed runs in LOG).
