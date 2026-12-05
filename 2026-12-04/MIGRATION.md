# Migration: 2D Urban Street Canyon (Jandaghian 2018)

## Paper
- **Title:** Flow and Pollutant Dispersion Model in a 2D Urban Street Canyons Using Computational Fluid Dynamics
- **Author:** Z. Jandaghian
- **Year:** 2018
- **Journal:** Computational Engineering and Physical Modeling
- **DOI / Link:** https://doi.org/10.22115/CEPM.2018.122506.1014  
  Open access PDF: https://www.jcepm.com/article_60258_472a3e1d1d1bd0e6ac41ccadbd855f3d.pdf
- **Original tool:** ANSYS Fluent 16.2 (SIMPLE, RANS + k-ε family)

## Mapping table (paper → OpenFOAM)

| Paper item              | OpenFOAM equivalent                          |
|-------------------------|----------------------------------------------|
| Solver                  | `simpleFoam` (steady) + `scalarTransport` FO |
| Turbulence              | `RNGkEpsilon` (paper preferred model)        |
| Mesh                    | `blockMesh` multi-block (~88 × 50 cells)     |
| Domain                  | 0.18 m × 0.24 m, AR = 1 (h = b = 0.06 m)     |
| Inlet velocity          | 2 m/s (Scenario 1)                           |
| Fluid                   | Newtonian air, ν = 1.5e-5 m²/s               |
| Pollutant               | Passive scalar `C` (line-source approx.)    |
| BCs                     | fixedValue inlet, noSlip walls, slip top     |
| Schemes                 | bounded Gauss linearUpwind / upwind          |
| Linear solvers          | GAMG (p), smoothSolver (U,k,ε,C)             |

## Assumptions (paper silent or incomplete)
1. Inlet turbulence intensity I = 5 %, length scale L = 0.07 × h → k = 0.015, ε ≈ 0.072.
2. Uniform inlet velocity profile (no atmospheric boundary-layer power law given).
3. Line source of ethane approximated by fixedValue C = 1 on street floor (bottom patch).
4. 2-D via empty front/back faces (thickness 0.01 m).
5. No buoyancy term activated (paper notes heat source ≈ 0 for the main runs).
6. Quantitative concentration tables not published; only qualitative statements (leeward > windward) and figures.

## Reference quantities
See `reference/reference_values.csv`. Primary checks:
- Inlet velocity = 2 m/s
- Concentration higher on leeward than windward (qualitative paper claim)
- Primary clockwise vortex expected from geometry

## Local run instructions
```bash
cd case
chmod +x Allrun Allclean
./Allrun          # requires OpenFOAM (v2212+ recommended)
# after run:
python3 ../verify.py
```

Expected runtime on a 4-core / 16 GB CI runner: < 10 min (steady RANS, ~4 k cells).

## Status
UNVALIDATED – case written and static checks pass; solver execution left to GitHub Actions.
