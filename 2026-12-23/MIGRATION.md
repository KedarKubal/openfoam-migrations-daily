# Migration: Analysis for Uniform Laminar Flow Past Circular and Square Cylinder by CFD

## Paper
- Title: Analysis for Uniform Laminar Flow Past Circular and Square Cylinder by CFD
- Authors: Lei Lei, Xinpeng Huang
- Year: ~2019
- Link: https://www.columbia.edu/~ll2998/documents/Vortex%20Shedding.pdf
- Proprietary tool: ANSYS Fluent

## Mapping Table
| Paper Setup | OpenFOAM Equivalent | File:line |
|-------------|---------------------|-----------|
| Solver: pressure-based unsteady laminar | pimpleFoam | system/controlDict |
| Turbulence: laminar | simulationType laminar | constant/turbulenceProperties |
| Mesh: non-uniform Zone A/B | blockMesh graded ~40x30 | system/blockMeshDict |
| Inlet: uniform U (Re=200) | fixedValue (1 0 0) | 0/U |
| Outlet: outflow | fixedValue p=0 / zeroGradient U | 0/p |
| Walls: no-slip | noSlip | 0/U |
| Symmetry: top/bottom | symmetry | 0/U, 0/p |
| Schemes: 2nd order | linearUpwind / Euler | system/fvSchemes |
| Fluid: air non-dim | nu=0.005 | constant/transportProperties |

## Assumptions
- Non-dimensional D=1, U=1, Re=200 (nu=0.005). Paper D=1.5 mm, air properties.
- Domain reduced slightly for CI speed (inlet ~15D, outlet ~30D).
- Coarse mesh (~1200 cells) vs paper's finer expanding grid.
- Δt=0.005, endTime=50 for ~7 shedding periods.
- St from force history period; Cd_mean ~1.5 (paper focuses on St/CL).

## Reference Values (Table 3, Re=200 square)
- St ≈ 0.145
- Cd_mean ≈ 1.50

## Local Run
```bash
cd case
./Allclean
./Allrun
```
Expected runtime: <10 min on 4-core.

## Notes
Faithful to paper laminar square-cylinder shedding; not a repeat of prior cylinder/LDC/BFS cases.
