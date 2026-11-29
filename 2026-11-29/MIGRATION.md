# Migration: Natural Convection in a Square Cavity (Bawazeer & Alsoufi, 2025)

**Paper:** Natural convection in a square Cavity: Effects of Rayleigh and Prandtl numbers on heat transfer and flow patterns  
**Authors:** Saleh A. Bawazeer, Mohammad S. Alsoufi  
**Year:** 2025  
**Link:** https://doi.org/10.1016/j.csite.2025.106680 (open access, ScienceDirect)  
**Original tool:** COMSOL Multiphysics (finite element)

## Mapping table

| Paper setup                  | OpenFOAM equivalent                          |
|------------------------------|----------------------------------------------|
| Solver                       | buoyantBoussinesqSimpleFoam (steady)         |
| Turbulence                   | laminar                                      |
| Mesh                         | blockMesh 80×80 structured 2D                |
| BCs                          | hotWall fixedValue T=305, coldWall T=295, adiabatic zeroGradient, noSlip walls |
| Schemes                      | linearUpwind for convection, Gauss linear laplacian |
| Linear solvers               | GAMG for p_rgh, smoothSolver for U/T         |
| Fluid                        | Newtonian, Pr=0.71, Boussinesq beta=1/300    |

## Assumptions (where paper silent)

- Geometry: unit square L=1 m (non-dimensionalised in paper; physical equivalent used).
- Exact DeltaT and beta not specified (standard Boussinesq air-like); values chosen to match Ra=10^4 exactly.
- Mesh density: paper used up to 256×256; we use 80×80 for CI runtime (<15 min).
- Steady laminar (valid for Ra=10^4).
- rho=1, Cp=1 implied for k=alpha in Nu calculation.
- Front/back empty for 2D.

## Reference values to reproduce

1. Average Nusselt number on hot wall: 2.2449 (Table 5, Ra=10^4, Pr=0.71)
2. Non-dimensional maximum velocity U_max * L / alpha ≈ 16.18 (de Vahl Davis 1983 benchmark; paper reports <0.2% deviation from literature)

Tolerance default ±10% (paper uncertainty smaller).

## Local run instructions

```bash
cd case
./Allclean
./Allrun
# then from parent: python3 verify.py
```

Expected runtime: ~2-5 min on 4-core for 80×80 mesh, 1000 iterations.

Status: UNVALIDATED (CI will update after run).
