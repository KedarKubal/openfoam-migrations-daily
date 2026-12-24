# Migration: CFD Investigation of Boundary Layer Development in Laminar Flow over Flat Plates

**Paper**: CFD Investigation of Boundary Layer Development in Laminar Flow over Flat Plates  
**Authors**: Amirah Mohamad Sahar, Nur Zafirah Mohd Sidek, Fatihah Saa’dah Abdul Hadi Ramachandran, Nur Syazana Anuar, Nur Asiah Mohd Makhatar  
**Year**: 2025  
**Link**: https://doi.org/10.37934/arnht.31.1.2337 (open access PDF)  
**Proprietary tool**: ANSYS Fluent R2 2023 (Student Version)

## Migration mapping

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: pressure-based SIMPLE, second-order upwind | buoyantBoussinesqSimpleFoam (SIMPLE), linearUpwind |
| Turbulence: laminar | simulationType laminar |
| Mesh: 2D structured with edge sizing/bias near wall | blockMesh structured 160x40x1 |
| BCs: velocity inlet U=1.5 m/s T=300 K, wall no-slip T=400 K, symmetry upstream and top, outlet pressure | fixedValue inlet, noSlip+fixedValue wall, symmetryPlane, fixedValue p_rgh outlet |
| Fluid: air ρ=1.225, μ=1.7894e-5, Pr=0.744, k=0.0242 | nu=1.461e-5, Pr=0.744176, beta=0, g=0 |
| Steady state | residualControl 1e-4, endTime 500 |
| Quantitative: average Nu, local Nu/Cf | wallHeatFlux + wallShearStress function objects + probes |

## Assumptions (paper silent)

- Domain height = 0.4 m (sufficient for BL at Re~1e5; paper figures imply large domain)
- Cell count ~160 (x) × 40 (y) (paper used inflation/edge sizing but no exact count; chosen for CI runtime <15 min)
- Upstream length = 1 m as stated, total domain 2 m
- No buoyancy (paper: negligible gravity)
- Constant properties, Newtonian, incompressible
- Front/back empty for 2D
- Tolerance ±10% (paper uncertainty not quantified beyond % error vs analytical)

## Reference values to reproduce (source)

- average_Nu (air) = 407.73667 (Table 2, Present Study CFD for Pr=0.744)
- local_Nu at x=0.5 m = 52.9210 (Table 3, Fluent for air)
- local_Cf at x=0.5 m = 0.0048 (Table 4, Fluent for air)

## Local run instructions

```bash
cd case
chmod +x Allrun Allclean
./Allrun
# then from parent: python3 verify.py
```

Expected runtime: <5 min on 4-core for 500 iterations (steady laminar).

GitHub Actions will execute Allrun and verify.py. Status remains UNVALIDATED until CI confirms.
