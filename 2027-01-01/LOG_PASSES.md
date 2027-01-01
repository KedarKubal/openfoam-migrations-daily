# LOG_PASSES.md

## Pass 1
- Initial case for baseline external BFS from Gungordu & Hasanli (2026), COMSOL SA to OpenFOAM simpleFoam + SpalartAllmaras.
- Geometry: h=0.0127 m, U=44.2 m/s, domain -12h to 30h.
- Coarse blockMesh.
- Function objects for probes and forceCoeffs.

## Pass 2
- Fixed BC coverage for all patches (inlet, outlet, walls, frontAndBack empty).
- Set residualControl 1e-4, relaxation 0.3/0.7.
- Allrun with set -e.

## Pass 3
- Dimensions: nu 1.56e-5, U consistent with Re_h ~36k.
- Inlet nuTilda = 1*nu (low intensity assumption, arithmetic: nuTilda ~ nu * (nu_t/nu) with nu_t/nu~1).
- Confirmed fvSchemes has div(phi,U), div(phi,nuTilda).
- Reference values from paper abstract.

Lessons from prior (2026-12-31): empty patches, probes path, residual controls applied.
