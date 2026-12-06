# Migration: Laminar Flow over a Flat Plate (Klazly & Bognár 2019)

**Paper:** Computational Fluid Dynamic Simulation of Laminar Flow over a Flat Plate  
**Authors:** Mohamad Mehi Alddin Klazly, Gabriella Bognár  
**Year:** 2019  
**Link:** https://ojs.uni-miskolc.hu/index.php/dms/article/view/5039  
**Original tool:** ANSYS Fluent R18.1  

## Setup Mapping

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: laminar steady (SIMPLE-like) | buoyantBoussinesqSimpleFoam (beta=0) |
| Turbulence: laminar | simulationType laminar |
| Mesh: ~100x60 structured with bias | blockMesh 120x40 with y-grading 15 |
| BC: velocity inlet U=1.5 m/s, T=300 K; plate no-slip T=400 K; pressure outlet; symmetry top | fixedValue / noSlip / fixedValue / zeroGradient / symmetry |
| Schemes: second-order upwind | linearUpwind |
| Fluid: air ρ=1.225, μ=1.7894e-5, k=0.0242, Pr=0.744 | nu=1.4607e-5, Pr=0.744 |

## Assumptions (paper silent or approximate)

- Domain height and exact upstream length not fully specified; used H=0.4 m, leading edge at inlet.
- Exact mesh bias and cell counts approximate.
- No buoyancy (beta=0).
- Steady-state residual criteria assumed similar to typical Fluent 1e-4..1e-6.
- Local Nu extraction simplified in verify.py.

## Reference values to reproduce

1. Average Nusselt number Nu_L ≈ 198.58 (paper Table 2, Fluent CFD)
2. Local Nusselt number at x=0.5 m ≈ 68.85 (paper Table 3, Fluent)

## Local run instructions

```bash
cd case
chmod +x Allrun Allclean
./Allrun
python3 ../verify.py
```

Expected runtime: <5 min on 4-core.
