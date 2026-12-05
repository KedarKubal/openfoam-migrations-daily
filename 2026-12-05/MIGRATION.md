# Migration: Numerical Investigation of 2D Turbulent Flow past a Circular Cylinder at Lower Subcritical Reynolds Number

**Paper**: Numerical Investigation of 2D Turbulent Flow past a Circular Cylinder at Lower Subcritical Reynolds Number
**Authors**: K. M. Sowoud, A. A. AL-Filfily, B. H. Abed
**Year**: 2020
**Link**: https://doi.org/10.1088/1757-899X/881/1/012160
**Original tool**: Ansys Fluent 19.1 with standard k-ε turbulence model

## Mapping table
| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: pressure-based, 2D, unsteady/turbulent | simpleFoam (steady RANS) or pimpleFoam; here simpleFoam for speed |
| Turbulence: standard k-ε | RAS kEpsilon |
| Mesh: unstructured tetrahedral with prism layers (3D model mentioned, but 2D) | snappyHexMesh on coarse background mesh, 2D by empty patches |
| BCs: inlet velocity, outlet pressure, walls no-slip, symmetry | inlet: fixedValue U, zeroGradient p, turbulentIntensityKineticEnergyInlet; outlet: zeroGradient U, fixedValue p; cylinder: noSlip; front/back: empty |
| Schemes: not specified | secondOrder or upwind for stability |
| Fluid: air ρ=1.225 kg/m³, μ=1.81e-5 Pa·s | nu = 1.478e-5 m²/s |

## Assumptions (paper silent on)
- Exact mesh resolution and y+ (assumed coarse for CI, y+ not resolved)
- Turbulence intensity at inlet (assumed 5%)
- Time step / steady vs unsteady (paper mentions unsteady, but for CI used steady)
- Domain size exact (used 70D x 18D approx)
- Span: paper has 0.4 m, for 2D forces adjusted

## Reference values to reproduce
1. Drag coefficient Cd = 0.028 for U=15 m/s (Re=5e4), source: Table 1
2. Drag force FD = 3.91 N for same, source: Table 1 (note: may be for 3D span)

## Local run instructions
cd case; ./Allrun
Expected runtime: <15 min on 4-core

verify.py checks postProcessing against reference_values.csv
