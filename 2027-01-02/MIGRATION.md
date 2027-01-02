# Migration: Reducing drag on a flat plate (Agriss et al. 2019)

**Paper**: Reducing drag on a flat plate subjected to incompressible laminar flow  
**Authors**: A. Agriss, M. Agouzoul, A. Ettaouil  
**Year**: 2019  
**Link**: https://doi.org/10.1051/matecconf/201928607006  
**Original tool**: ANSYS FLUENT  

## Mapping

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: pressure-based steady | simpleFoam |
| Turbulence: laminar | simulationType laminar |
| Mesh: structured (assumed) | blockMesh 80x40 |
| BC inlet: velocity | fixedValue U=(1 0 0) |
| BC plate: no-slip | noSlip |
| BC outlet: pressure | fixedValue p=0 |
| Fluid: incompressible Newtonian | nu=0.01 (Re=100, L=1, U=1) |
| Schemes: (unspecified, typically 2nd) | linearUpwind, Gauss linear |
| Linear solvers: (unspecified) | GAMG / smoothSolver |

## Assumptions
- Plate length L=1 m, free-stream U=1 m/s, domain 2 m x 0.5 m (half height, symmetry).
- 2D empty front/back.
- Cd reported for flat plate (figure 4a) at Re=100 is 0.325 (Table 2).
- Force coefficient uses A=1 (unit depth), rho=1.
- Paper silent on exact domain size, mesh count, schemes; standard values chosen for CI runtime <15 min.

## Reference values
- Cd = 0.325 ±10% (Table 2, Re=100, flat plate 4a)

## Local run
```bash
cd case
./Allrun
python3 ../verify.py
```
Expected runtime: ~2-5 min on 4-core.
