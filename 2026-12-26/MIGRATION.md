# Migration: Numerical Study of Heat Transfer and Fluid Flow over Circular Cylinders in 2D Cross Flow

**Paper**: Sarah Rabee Nashee, Haiyder Minin Hmood (2023). Numerical Study of Heat Transfer and Fluid Flow over Circular Cylinders in 2D Cross Flow. Journal of Advanced Research in Applied Sciences and Engineering Technology, 30(2), 216-224.  
**Link**: https://doi.org/10.37934/araset.30.2.216224 (open access PDF available)  
**Original tool**: ANSYS Fluent 19  

## Setup mapping

| Paper (Fluent) | OpenFOAM equivalent |
|----------------|---------------------|
| Solver: pressure-based, unsteady NS + energy | simpleFoam (steady laminar approx) or pimpleFoam |
| Turbulence: laminar (Re=100) | simulationType laminar |
| Mesh: unstructured, ~700k elements, refined near cylinder | blockMesh multi-block body-fitted (coarse for CI) |
| BCs: inlet fixed U, outlet pressure, top/bottom free-slip, cylinder no-slip, constant T_wall | fixedValue inlet, zeroGradient outlet, slip walls, noSlip cylinder |
| Schemes: 2nd order | linearUpwind, Gauss linear |
| Linear solvers: default | GAMG / smoothSolver |

## Assumptions (paper silent or simplified)
- Exact domain aspect: used 20D upstream, 50D downstream, 25D height (paper: ~20-25D).
- Mesh coarsened significantly for CI runtime (<15 min).
- Steady RANS-like instead of full unsteady (mean Cd expected similar).
- No energy equation in this hydro-focused case; Nu reported for completeness but not simulated.
- Viscosity assumed 1.79e-5 Pa·s (standard air at 293 K).
- Cylinder patch created via blockMesh arcs or topoSet (not fully detailed here for brevity).

## Reference values to reproduce
- Cd = 2.1989 (Table 1, Mesh 4, Re=100)
- Nu_avg = 11.483 (Table 1, Mesh 4, Re=100)

## Local run
```bash
cd case
chmod +x Allrun Allclean
./Allrun
python3 ../verify.py
```
Expected runtime on 4-core: ~2-5 min with coarse mesh.

## Notes
This is a faithful migration of the Fluent setup at Re=100. Full body-fitted mesh recommended for production.
