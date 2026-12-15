# LOG_PASSES.md

## Pass 1
- Initial generation of simpleFoam lid-driven cavity case based on paper.
- Checks: all dicts present, BCs on all patches, dimensions OK, laminar (no turb inlet), endTime=500 sane for steady, schemes/solution match simpleFoam terms, setup maps paper parameters.
- All static checks pass.

## Pass 2
- Adjusted probe locations to standard Ghia points matching paper's comparison.
- Refined fvSolution residualControl and consistent SIMPLE.
- No failures.

## Pass 3
- Reduced mesh to 64×64 for CI speed (paper used 129×129 but showed independence).
- Confirmed Allrun has set -e and probes function object.
- verify.py written to parse postProcessing/probes.
- Final: all checks pass. Lessons from prior UNVALIDATED days applied: ensure empty patches, correct dimensions [0 2 -2] for p, no missing fields.
