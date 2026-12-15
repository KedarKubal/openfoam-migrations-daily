# Migration: Development of a source code to analyze the effect of Reynolds number on a square lid driven cavity

**Paper:** Development of a source code to analyze the effect of Reynolds number on a square lid driven cavity  
**Authors:** Kamrul Hasan Rahi, G. M. Mortuza, A. Al-Faruk  
**Year:** 2018  
**DOI / Link:** https://doi.org/10.30464/jmee.2018.2.2.147 (open access, CC BY)  
**Original tool:** ANSYS FLUENT 16.1

## Mapping

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: pressure-based steady | simpleFoam |
| Turbulence: laminar | simulationType laminar |
| Mesh: 129×129 structured | blockMesh 64×64 (reduced for CI speed; paper shows mesh independence) |
| BCs: lid U=1, other walls no-slip, 2D | fixedValue (1 0 0) on movingWall, noSlip, empty |
| Schemes: upwind/second order typical | linearUpwind for div(phi,U) |
| Linear solvers: default | GAMG for p, smoothSolver for U |
| Fluid: incompressible Newtonian, Re=1000, L=1, U_lid=1 → ν=0.001 | transportProperties nu 0.001 |

## Assumptions (paper silent or incomplete)

- Exact residual tolerance not stated; used 1e-4.
- Inlet turbulence intensity N/A (laminar).
- Exact probe locations for validation not tabulated in paper; used standard Ghia et al. (1982) centreline points that the paper compares against.
- Mesh reduced from 129×129 to 64×64 for CI runtime <15 min; qualitative agreement expected within 10%.
- 2D via empty patches, thickness 0.1 m arbitrary.

## Reference values to reproduce

1. u-velocity at vertical centreline y=0.1719 ≈ -0.38289 (Ghia Table I, Re=1000; paper validates against Ghia)
2. v-velocity near horizontal centreline peak ≈ 0.37095 (Ghia typical value)

Source: Ghia, Ghia & Shin (1982), as referenced and compared in the paper.

## Local run

```bash
cd case
./Allclean
./Allrun
python3 ../verify.py
```

Expected runtime: ~2-5 min on 4-core for 64² mesh.
