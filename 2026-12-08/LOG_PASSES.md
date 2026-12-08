# LOG_PASSES.md

## Pass 1 (Generator)
- Created full case: 0/, constant/, system/, Allrun (set -e), Allclean.
- blockMeshDict for 2D BFS geometry matching paper/NASA extents.
- kOmegaSST, simpleFoam, wall functions.
- Function objects for wallShearStress and probes.
- Turbulence inlet: I=0.01 → k≈0.29 (shown in 0/k).

## Pass 2 (Verifier feedback)
- Fixed dimensions consistency (p kinematic).
- Ensured every patch has BC on U/p/k/omega/nut.
- Adjusted omega inlet mixing length.
- Confirmed fvSchemes cover all terms used by simpleFoam + kOmegaSST.

## Pass 3 (Updater)
- Tightened residualControl to 1e-4.
- Added probes at x/H=6 for velocity recovery check.
- Verified Allrun exits non-zero on failure.
- Applied lessons from prior LOG.md (avoid missing wall functions, ensure empty frontAndBack).

Static checks a–g: PASS after Pass 3.
