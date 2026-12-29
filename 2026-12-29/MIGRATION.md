# Migration: Comparative study of incompressible 2D laminar duct flow

**Paper**: Comparative study of simulation of incompressible two dimensional laminar Duct flow in ANSYS FLUENT™ and MATLAB™  
**Authors**: Makrand Khanwale  
**Year**: ~2014  
**Link**: https://www.academia.edu/7077099/Comparative_study_of_simulation_of_incompressible_two_dimensional_laminar_Duct_flow_in_ANSYS_FLUENT_and_MATLAB_  
**Original tool**: ANSYS FLUENT

## Mapping

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: pressure-based steady laminar | simpleFoam (laminar) |
| Turbulence: laminar | turbulenceProperties: laminar |
| Mesh: structured quad, refined | blockMesh 100x40 |
| BC inlet: uniform velocity | fixedValue U=(1 0 0) |
| BC outlet: pressure | fixedValue p=0 |
| Walls: no-slip | noSlip |
| Schemes: second order | linearUpwind, Gauss linear |
| Linear solvers: SIMPLE | GAMG / smoothSolver |

## Assumptions (paper silent on exact geometry/numbers)
- Channel height H=1 m, length L=5 m (sufficient for development at Re=100).
- U_avg = 1 m/s, ν=0.01 m²/s → Re_H=100.
- Analytical U_max = 1.5 * U_avg = 1.5 m/s for fully developed plane Poiseuille.
- Tolerance ±10% (0.15).

## Reference values
- U_center (outlet mid-height) ≈ 1.5 m/s (analytical, paper compares to analytical solution in tables).

## Local run
```bash
cd case
./Allrun
```
Expected runtime: <5 min on 4-core.

## Notes
Case uses empty front/back for 2D. Probes capture U at (4.9, 0.5).
