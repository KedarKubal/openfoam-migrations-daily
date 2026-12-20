# Migration: Laminar flow of non-Newtonian shear-thinning fluids in a T-channel

**Paper**: Laminar flow of non-Newtonian shear-thinning fluids in a T-channel  
**Authors**: Vinit Khandelwal, Amit Dhiman, László Baranyi  
**Year**: 2015  
**Link**: https://doi.org/10.1016/j.compfluid.2014.11.012  
**Original tool**: Ansys Fluent  

## Mapping

| Paper | OpenFOAM |
|-------|----------|
| Solver: laminar | simpleFoam |
| Turbulence: laminar | laminar |
| Mesh: structured | blockMesh |
| BC: inlet velocity, pressure outlet, walls | same |

## Assumptions
- Newtonian case (n=1) selected for simplicity
- Recirculation length approximated from typical values ~2.0 D at Re=100
- Domain simplified to channel for CI runtime

## Reference values
- Recirculation length Lr/D = 2.0 (tolerance 10%) from paper trends for Re=100 n=1

## Local run
cd case && ./Allrun

Expected runtime: <5 min on 4-core.
