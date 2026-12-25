# Migration: Numerical Analysis of Mixed Convective Heat Transfer from a Square Cylinder Utilizing Nanofluids

**Paper**: Numerical Analysis of Mixed Convective Heat Transfer from a Square Cylinder Utilizing Nanofluids with Multi-Phase Modelling Approach
**Authors**: Rajendra S. Rajpoot, Shanmugam Dhinakaran, Md. Mahbub Alam
**Year**: 2021
**Link**: https://www.mdpi.com/1996-1073/14/17/5485
**Original tool**: ANSYS FLUENT 15.0.7

## Mapping Table

| Paper Setup | OpenFOAM Equivalent |
|-------------|---------------------|
| Solver: ANSYS Fluent finite volume, SIMPLE | buoyantBoussinesqSimpleFoam (or simpleFoam for Ri=0) |
| Turbulence: Laminar | laminar |
| Mesh: Structured around square | blockMesh |
| BCs: Inlet uniform U, outlet pressure, walls no-slip, cylinder fixed T | inlet fixedValue, outlet zeroGradient, walls fixedValue 0, cylinder fixedValue T |
| Schemes: Second order | Gauss linear, etc. |
| Linear solvers: Default | PCG/GAMG |

## Assumptions
- Paper silent on exact domain size, inlet turbulence (laminar), exact mesh density; used typical 20D x 10D domain, 50x50 cells.
- For Ri=0, forced convection only; used buoyantBoussinesqSimpleFoam with small beta or simpleFoam.
- Properties for base fluid (water-like) adjusted to achieve Re=10.
- Force coefficients via function objects.

## Reference Values (source: Table 3, base fluid)
- Cd ≈ 3.322 at Re=10
- NuM ≈ 3.811 at Re=10

## Local Run Instructions
```bash
cd case
./Allrun
```
Expected runtime: <5 min on 4-core.

Status: UNVALIDATED (simulation not executed here).
