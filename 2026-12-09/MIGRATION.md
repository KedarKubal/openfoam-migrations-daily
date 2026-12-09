# Migration: Plane Poiseuille Flow (ANSYS Fluent to OpenFOAM)

## Paper
- **Title**: Verification of Navier-Stokes Equations Analytical Solutions in ANSYS Fluent – Plane Poiseuille Flow
- **Authors**: Ivana Cvetkovic, Aleksandar Cvetkovic
- **Year**: 2025
- **Link**: http://doi.fil.bg.ac.rs/pdf/eb_ser/mongeometrija/2026-10/mongeometrija-2026-10-ch46.pdf
- **DOI**: 10.18485/mongeometrija.2026.10.ch46
- **Original tool**: ANSYS Fluent

## Setup Mapping

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: ANSYS Fluent laminar | simpleFoam (steady laminar) |
| Turbulence: laminar | simulationType laminar |
| Mesh: structured quad, finer near walls | blockMesh 50x20x1, grading 1 |
| BCs: no-slip walls, pressure driven | inlet fixedValue U=0.008, outlet p=0, walls noSlip |
| Fluid: Newtonian, constant viscosity | nu=0.001 m2/s |
| Geometry: parallel plates | channel L=0.5 m, H=0.02 m |

## Assumptions (paper silent on exact values)
- Channel height H=0.02 m, length 0.5 m (sufficient for development at low Re)
- nu=0.001 m²/s, inlet U=0.008 m/s → analytical U_max ≈ 0.0125 m/s, U_avg=0.00833 m/s
- No body forces, incompressible, isothermal
- 2D via empty patches

## Reference values to reproduce
1. Centerline velocity U_c ≈ 0.0125 m/s (analytical parabolic, Fig. 1/2)
2. Average velocity U_avg ≈ 0.00833 m/s (analytical)
3. Parabolic profile shape (qualitative from figures)

## Local run instructions
```bash
cd case
./Allclean
./Allrun
python3 ../verify.py
```
Expected runtime: <1 min on 4-core.

## Notes
Uses probes functionObject for centerline U sampling near outlet.
