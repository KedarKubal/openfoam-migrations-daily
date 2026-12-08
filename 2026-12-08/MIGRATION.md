# Migration: 2D Turbulent Backward-Facing Step (Driver–Seegmiller)

## Paper
- **Title:** Comparison of turbulent flow simulation results in 2d backward facing step channel using Ansys Fluent and Comsol Multiphysics programs
- **Authors:** Murodil Madaliev et al.
- **Year:** 2024
- **Link:** https://www.bio-conferences.org/articles/bioconf/pdf/2024/64/bioconf_ForestryForum2024_03041.pdf
- **Original tool:** Ansys Fluent (SST turbulence model)

## Mapping
See main analysis. OpenFOAM: `simpleFoam` + `kOmegaSST`, `blockMesh`, wall functions.

## Assumptions
- Inlet: uniform free-stream + I=1 % (paper does not tabulate exact BL profile).
- Domain: standard 8H inlet height, ER=1.125, to x/H≈24.
- ν calculated from Re_H≈36 000, U=44.2 m/s, H=0.0127 m.
- Steady RANS, 1000 iterations max.

## Local run
```bash
cd case
chmod +x Allrun Allclean
./Allrun
```
Expected runtime on 4-core: 5–12 min (coarse mesh).

## Expected outputs
- `postProcessing/wallShear/...` for skin friction
- `postProcessing/probes/...` for velocity samples
- Reattachment ~6.3 H (target experimental 6.26)
