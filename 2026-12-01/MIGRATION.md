# Migration: 2D Backward-Facing Step (Hossain et al. 2013)

**Paper:** Numerical Investigation of Fluid Flow Through A 2D Backward Facing Step Channel  
**Authors:** Mohammad A. Hossain, Md. Taibur Rahman, Shakerur Ridwan  
**Year:** 2013  
**Link:** https://www.ijert.org/research/numerical-investigation-of-fluid-flow-through-a-2d-backward-facing-step-channel-IJERTV2IS100716.pdf  
**Original tool:** ANSYS Fluent  

## Mapping

| Paper | OpenFOAM |
|-------|----------|
| Pressure-based SIMPLE, 2nd upwind, laminar | simpleFoam + laminar |
| ER=2, h=5 mm, water, Dh=2h | blockMesh 2 blocks, nu=1e-6 |
| Inlet U from Re, walls no-slip, outlet p=0 | standard BCs |
| X1/h=3.8 @ Re=100 (Table 2) | target for verify.py |

## Assumptions
- Inlet length = 5h (paper silent)
- Steady laminar at Re=100
- nu = 1e-6 m²/s
- Downstream = 20h as stated

## Local run
```bash
cd case
./Allclean
./Allrun
python3 ../verify.py
```
Expected runtime: <5 min on 4-core.

## Reference values
See reference/reference_values.csv (from Table 1 & 2).
