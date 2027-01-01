# MIGRATION.md

## Paper
**Title:** Numerical Investigation of Passive Flow Control over an External Backward-Facing Step Using Rigid and Elastic Plates  
**Authors:** Baris Gungordu, Matin Hasanli  
**Year:** 2026  
**Link:** https://www.mdpi.com/2076-3417/16/14/7321  
**Proprietary tool:** COMSOL Multiphysics 6.2  

Baseline (no plate) external BFS validated against Driver & Seegmiller experiment. URANS + Spalart-Allmaras.  

## Mapping table

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: URANS | simpleFoam (steady) |
| Turbulence: Spalart-Allmaras | SpalartAllmaras |
| Mesh: COMSOL FEM | blockMesh (coarse hex) |
| BCs: freestream inlet, no-slip walls, pressure outlet | fixedValue U, noSlip, fixedValue p=0 |
| Schemes: default COMSOL | linearUpwind, etc. |
| Linear solvers: COMSOL | GAMG / smoothSolver |

## Assumptions
- Paper silent on exact inlet BL profile; used uniform U=44.2 m/s.
- Exact mesh density not given; coarse ~ few thousand cells for CI.
- 2D approximation of external flow.
- Steady state sufficient for mean reattachment.
- nu = 1.56e-5 m2/s for air at ~Re_h=36000.

## Reference values to reproduce
1. xr/h = 6.34 (paper baseline range 6.18-6.34, from abstract/text)
2. cB = 0.205 (base drag coefficient, paper)

Source: Abstract and Section 3.

## Local run
```bash
cd case
./Allrun
python3 ../verify.py
```
Expected runtime: <5 min on 4-core for this coarse mesh.
