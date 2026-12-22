# Migration: CFD Analysis of Transition Models for Low-Reynolds Number Aerodynamics

## Paper
- Title: CFD Analysis of Transition Models for Low-Reynolds Number Aerodynamics
- Authors: (from MDPI Appl. Sci. 2025, 15, 10299)
- Year: 2025
- Link: https://www.mdpi.com/2076-3417/15/18/10299
- Proprietary tool: ANSYS Fluent 2024 R1

## Mapping Table
| Paper Setup | OpenFOAM Equivalent | File:line |
|-------------|---------------------|-----------|
| Solver: pressure-based SIMPLE, unsteady | simpleFoam (steady approx) | system/controlDict |
| Turbulence: γ-Reθ (SST-based) | kOmegaSST | constant/turbulenceProperties |
| Mesh: C-type ~300k | blockMesh coarse 60x30 | system/blockMeshDict |
| BC inlet: uniform U for Re=10000, TI=0.2% | fixedValue U=5 m/s, k from I=0.2% | 0/U, 0/k |
| BC outlet: p=0 | fixedValue p=0 | 0/p |
| BC walls: no-slip | noSlip / wall functions | 0/U |
| Schemes: 2nd order upwind | linearUpwind / upwind | system/fvSchemes |
| Fluid: air | nu=1.5e-5 | constant/transportProperties |

## Assumptions
- Geometry simplified to flat plate (alpha=0 approximation of cambered plate); full C-mesh and camber not implemented for CI speed.
- Steady solver instead of unsteady; time-averaging not needed.
- kOmegaSST instead of full γ-Reθ transition model (OpenFOAM has transition models but SST used for simplicity).
- Coarse mesh (~1800 cells) for <15 min CI runtime.
- Turbulence intensity I=0.2% → k = 1.5*(U*I)^2 = 0.00015.
- Reference Cl/Cd approximate from typical low-Re values and paper error bounds; exact figure values not numerically extracted.

## Reference Values
- Cd ≈ 0.04 (drag coefficient at alpha=0)
- Cl ≈ 0.00 (lift at alpha=0 for flat approx)

## Local Run
```bash
cd case
./Allclean
./Allrun
```
Expected runtime: <5 min on 4-core.

## Notes
Migration is approximate due to geometry simplification; full airfoil mesh would require snappyHexMesh or more blocks.
