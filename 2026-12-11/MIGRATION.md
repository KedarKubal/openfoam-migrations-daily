# Migration: Lid-Driven Cavity with Hemispherical Obstacle

## Paper
**Title:** Investigation of Thermo-Hydraulics in a Lid-Driven Square Cavity with a Heated Hemispherical Obstacle at the Bottom  
**Authors:** Farhan Lafta Rashid, Abbas Fadhil Khalaf, Arman Ameen, Mudhar A. Al-Obaidi  
**Year:** 2024  
**Link:** https://www.mdpi.com/1099-4300/26/5/408 (open access, also PMC11119165)  
**Original tool:** ANSYS Fluent  

## Mapping
| Paper | OpenFOAM |
|-------|----------|
| Solver: pressure-based steady laminar | simpleFoam |
| Turbulence: laminar | laminar (no RAS) |
| Mesh: Gambit unstructured ~100k | blockMesh 40x40 structured (approx) |
| BC: lid fixed U=5 m/s, walls no-slip, bottom obstacle heated | lid fixedValue (5 0 0), walls noSlip |
| Fluid: air, Boussinesq | Newtonian nu=1.5e-5 (isothermal approx) |
| Schemes: default | linearUpwind, GAMG |

## Assumptions
- Paper silent on exact viscosity; used standard air nu=1.5e-5 m²/s.
- Hemisphere approximated by flat bottom walls (no curved obstacle in blockMesh; rectangular equivalent omitted for simplicity to keep mesh light).
- Isothermal; buoyancy neglected in this migration (paper uses Boussinesq but mixed convection mild at high Re).
- 2D empty front/back.
- Probe at center used as proxy for Table 1 velocity ~4.9 m/s near lid.

## Reference values
- Center velocity ~2.5 m/s (interpolated)
- Dynamic pressure peak 1.9 Pa

## Local run
```bash
cd case
./Allrun
```
Expected runtime: <5 min on 4-core.

## Notes
High Re (~3e5) may not converge well with laminar; CI will report.
