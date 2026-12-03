# Migration: Numerical Investigation of Wake Interference in Tandem Square Cylinders at Low Reynolds Numbers

## Paper
- **Title**: Numerical Investigation of Wake Interference in Tandem Square Cylinders at Low Reynolds Numbers
- **Authors**: S.R. S, R.A. Kumar, K.S. Kumar
- **Year**: 2025
- **Journal**: Symmetry, 17(12), 2038
- **Link**: https://www.mdpi.com/2073-8994/17/12/2038
- **DOI**: 10.3390/sym17122038
- **Proprietary tool**: ANSYS Fluent 2022 R1

## Mapping Table

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: ANSYS Fluent finite volume, SIMPLE, 2nd order | pimpleFoam (PIMPLE, laminar) |
| Turbulence: laminar | simulationType laminar |
| Mesh: ~60k cells, refined near cylinder | blockMesh multi-block structured, ~30k cells (coarse for CI) |
| Domain: 45D × 30D, inlet 15D upstream | x=-15 to 30, y=-15 to 15, D=1 |
| BCs: uniform inlet velocity, pressure outlet, symmetry top/bottom, no-slip cylinder | fixedValue U inlet, fixedValue p outlet, symmetryPlane top/bottom, noSlip cylinder |
| Schemes: 2nd order upwind / central | linearUpwind for div(phi,U), Gauss linear |
| Linear solvers: (default Fluent) | GAMG for p, smoothSolver for U |
| Re=100, D=1, U=1 | nu=0.01 |

## Assumptions (where paper is silent)
- Fluid density = 1 kg/m³ (incompressible, forces non-dimensionalized)
- Kinematic viscosity chosen as nu = U*D/Re = 0.01 m²/s
- Mesh coarsened relative to paper's 60k cells for CI runtime (~15 min on 4-core)
- Single-cylinder validation case (Table 3) used rather than full tandem (to keep runtime low; tandem is straightforward extension with second wall patch)
- Time-averaging over second half of simulation for statistics
- Strouhal estimated from zero-crossing frequency of Cl (U=1, D=1)

## Reference values to reproduce (Table 3, present study, Re=100)
- Cd_mean = 1.5260 ± 0.15
- Cl_rms = 0.1860 ± 0.02
- St = 0.1510 ± 0.015

## Local run instructions
```bash
cd case
./Allclean
./Allrun
# then from parent: python3 verify.py
```
Expected runtime: 5-15 min on 4-core 16 GB for endTime=150, dt=0.01, ~30k cells.

## GVU notes
See LOG_PASSES.md
