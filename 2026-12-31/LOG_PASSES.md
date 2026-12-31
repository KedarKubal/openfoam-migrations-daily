# LOG_PASSES.md

## Pass 1
- Initial generation of case based on paper geometry (B=0.04 m, H=0.05 m, β=0.8).
- simpleFoam, laminar, blockMesh with ~1k cells.
- Uniform inlet 0.015 m/s for Re_B=40.
- Probe for Ux.

## Pass 2
- Adjusted residualControl and relaxation for better convergence on coarse mesh.
- Confirmed all BCs cover every patch.
- Added set -e to Allrun.

## Pass 3
- Verified dimensions consistent (nu, U).
- Updated reference to interpolated front-face u/Uo.
- Ensured function object writes to postProcessing.

Lessons from prior (2026-12-30): careful with empty patches, probes path, residual controls.
