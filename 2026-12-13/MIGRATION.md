# Migration: Laminar Couette-Poiseuille Channel Flow (ANSYS Fluent to OpenFOAM)

## Paper
- **Title**: Entry Length Requirements for Two- and Three-Dimensional Laminar Couette–Poiseuille Flows
- **Authors**: Bayode E. Owolabi, David J. C. Dennis, Robert J. Poole
- **Year**: 2019
- **Link**: https://www.researchgate.net/publication/333741734_Entry_Length_Requirements_for_2D_and_3D_Laminar_Couette-Poiseuille_Flows
- **DOI**: 10.1115/1.4043986
- **Original tool**: ANSYS Fluent

## Setup Mapping

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: ANSYS Fluent laminar steady | simpleFoam |
| Turbulence: laminar | simulationType laminar |
| Mesh: structured Cartesian | blockMesh 100x40x1 |
| BCs: moving wall, fixed wall, inlet/outlet | top fixedValue (1 0 0), bottom noSlip, inlet fixedValue, outlet zeroGradient p fixed |
| Fluid: Newtonian constant nu | nu=0.001 m2/s |
| Geometry: 2D channel H=1, L long | L=20, H=1 |
| Pure Couette (no dp/dx) | zero pressure gradient |

## Assumptions (paper silent on exact pure Couette params)
- Pure Couette limit (r→∞, no pressure gradient) for analytical linear profile
- H=1 m, U_wall=1 m/s, nu=0.001 → Re_H=1000
- Domain length 20H sufficient for development from uniform inlet
- 2D via empty patches, isothermal incompressible
- Probe near outlet (x=19) for fully developed check

## Reference values to reproduce
1. Ux(y=0.5) = 0.5 m/s (analytical linear U=y*Uwall, paper Fig. 3 agrees with analytical)
2. Ux(y=0.25) = 0.25 m/s
3. Ux(y=0.75) = 0.75 m/s

## Local run instructions
```bash
cd case
./Allclean
./Allrun
python3 ../verify.py
```
Expected runtime: <2 min on 4-core.

## Notes
Uses probes functionObject. Inlet uniform 0.5 m/s (bulk); develops to linear. Tolerance ±5%.
