# Migration: Wake Dynamics and Vortex Synchronization in Multi-Cylinder Arrays

**Paper**: Wake Dynamics and Vortex Synchronization in Multi-Cylinder Arrays: A Computational Insight into Aerodynamic Performance and Flow Interference  
**Authors**: Sunil Chamoli, Chidanand K. Mangrulkar, Anirudh Uniyal et al.  
**Year**: 2025  
**Link**: https://www.mdpi.com/2079-3197/13/11/271  
**Original tool**: ANSYS Fluent 2019  

## Mapping table

| Paper parameter | OpenFOAM equivalent | Location |
|-----------------|---------------------|----------|
| Solver | pimpleFoam (transient incompressible) | Allrun |
| Turbulence | laminar | constant/turbulenceProperties |
| Mesh | blockMesh multi-block around square | system/blockMeshDict |
| BC inlet | fixedValue U=(1 0 0) | 0/U |
| BC outlet | zeroGradient U, fixedValue p=0 | 0/U, 0/p |
| BC walls (cylinder) | noSlip | 0/U |
| Schemes | Euler ddt, linearUpwind div | system/fvSchemes |
| Linear solvers | GAMG for p, smoothSolver for U | system/fvSolution |
| Time step | 0.01 (CFL ~0.5 estimated) | system/controlDict |
| Forces | forceCoeffs functionObject | system/controlDict |

## Assumptions (paper silent or simplified)

- Single square cylinder only (paper validates single before multi-cylinder arrays).
- Domain size -10 to 30 in x, -5 to 5 in y (standard to minimize blockage; paper uses larger but not specified exactly for single).
- 2D extrusion 0.1 in z with empty patches.
- nu = 0.01 for Re=100 with U=1, D=1 (paper uses dimensional but results nondimensional).
- Coarse mesh (~ few thousand cells) for CI runtime <15 min; paper used up to 275k for multi.
- Slip on top/bottom (far-field approximation; paper likely symmetry or wall far away).
- Mean Cd and St extracted from last half of simulation.

## Reference values to reproduce

1. Mean drag coefficient Cd = 1.50 at Re=100 (paper §4.2.2 / Figure 4, single square cylinder).
2. Strouhal number St = 0.150 at Re=100 (paper §4.2.2).

## Local run instructions

```bash
cd case
chmod +x Allrun Allclean
./Allrun
# Then from parent:
python3 ../verify.py
```

Expected runtime on 4-core: ~5-10 min for endTime=50.

## Expected runtime
<15 min on CI runner.
