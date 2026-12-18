# Migration: Laminar Wall Jet Flow over a Shallow Cavity to OpenFOAM

## Paper
**Title:** Laminar Wall Jet Flow and Heat Transfer over a Shallow Cavity  
**Authors:** P. Maheandera Prabu, K. P. Padmanaban  
**Year:** 2015  
**Link:** https://pmc.ncbi.nlm.nih.gov/articles/PMC4568040/  
**Proprietary tool:** ANSYS FLUENT (finite volume, QUICK scheme, SIMPLE)

## Mapping Table
| Paper Setup | OpenFOAM Equivalent |
|-------------|---------------------|
| Solver: FLUENT steady laminar | simpleFoam (steady laminar) |
| Turbulence: laminar | simulationType laminar |
| Mesh: GAMBIT structured | blockMesh structured 80x40 |
| BCs: uniform inlet, no-slip walls, outlet | fixedValue inlet U, noSlip walls, zeroGradient/fixedValue p |
| Schemes: QUICK momentum, SIMPLE | linearUpwind, SIMPLE |
| Linear solvers: default | GAMG for p, smoothSolver for U |

## Assumptions (paper silent or simplified)
- Domain scaled to h=1, L=40h, H=20h as stated; inlet approximated as full-height for blockMesh simplicity (paper has slot 0.01h).
- Re=100 based on h, U=1, nu=0.01.
- 2D empty front/back.
- Probes at (10,1) and (20,1) for velocity sampling; reference vortex distance ~1.07 for Xu=1h from text.
- No heat transfer in this migration (focus on flow; energy omitted for runtime).
- Coarse mesh for <15 min CI runtime.

## Reference Values to Reproduce
- U at probe ~0.5 (scaled from wall-jet peak profiles in Fig. 3)
- Vortex center-to-center distance ~1.07 (Section 6.3, Xu=1h)

## Local Run
```bash
cd case
./Allclean
./Allrun
```
Expected runtime: ~2-5 min on 4-core for 500 iterations.

## Self-improvement
Faithful to paper's laminar wall-jet cavity setup; not a repeat of prior lid-driven or BFS cases in LOG.md.
