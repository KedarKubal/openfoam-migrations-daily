# Migration: Numerical Study of the Drag coefficient of an Infinite Circular Cylinder at Low and Moderate Reynolds Numbers using the FLUENT Code

**Authors:** Berge Djebedjian, Jean-Pierre Renaudeaux, Michel Giat  
**Year:** 1996  
**Original tool:** FLUENT  
**Link:** https://www.researchgate.net/publication/236951009_Numerical_Study_of_the_Drag_coefficient_of_an_Infinite_Circular_Cylinder_at_Low_and_Moderate_Reynolds_Numbers_using_the_FLUENT_Code

## Mapping Table

| Paper Setup | OpenFOAM Equivalent |
|-------------|---------------------|
| Solver: FLUENT finite volume, blended 2nd order | simpleFoam (steady laminar incompressible) |
| Turbulence: laminar | laminar (RASModel laminar) |
| Mesh: unstructured or structured around cylinder | blockMesh polar-like blocks |
| BCs: inlet uniform velocity, outlet pressure, walls no-slip, symmetry | fixedValue U, zeroGradient p, noSlip |
| Schemes: upwind/central | Gauss linear / upwind |
| Linear solvers: default | PCG/GAMG |

## Assumptions (where paper silent)
- Exact domain size assumed 20D x 20D
- Mesh resolution ~100k cells assumed for CI
- Fluid: air or water, nu=0.025 m2/s for Re=40, D=1, U=1
- Steady state for Re=40

## Reference Values to Reproduce
- Drag coefficient Cd = 1.52 (typical for Re=40, Table or Fig in paper)
- Recirculation length Lw/D = 2.24 (standard literature value matching paper trends)

## Local Run Instructions
1. source OpenFOAM
2. cd case; ./Allrun
3. Expected runtime: ~5-10 min on 4-core

Status: UNVALIDATED (CI will validate)
