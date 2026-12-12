# Migration of Ramos et al. (2023) laminar pipe flow

## Paper
**Title:** Numerical simulation and validation of laminar flow through a 2D pipe using computational fluid dynamics  
**Authors:** Mario Cerrogrande Ramos, Antonella Lombardi Costa, Vitor Vasconcelos Araújo Silva, Cláubia Pereira Bezerra Lima, Maria Auxiliadora Fortini Veloso  
**Year:** 2023  
**Link:** https://ojs.brazilianjournals.com.br/ojs/index.php/BRJD/article/view/64089 (open access)  
**Proprietary tool:** Ansys Fluent 2019 R3  

## Mapping
| Paper | OpenFOAM |
|-------|----------|
| Fluent 2019 R3, finite volume, SIMPLE, laminar | simpleFoam, laminar |
| 2D axisymmetric half-pipe, structured mesh 38x284 | blockMesh wedge, 80x40x1 |
| Helium, Re=1500, Vavg=0.8211 m/s, D=0.015876 m | nu=8.69e-6 m2/s |
| Inlet velocity (uniform or developed), no-slip wall, outlet | fixedValue inlet, noSlip wall, fixedValue p outlet |
| 2nd order QUICK / centered | linearUpwind / Gauss linear |

## Assumptions
- Paper silent on exact density/viscosity numbers (extracted from NIST at 7.07 MPa, 491 C; used kinematic from Re).
- Domain shortened to L=0.16 m (~10 D) for CI runtime; full paper L=2*90D ~2.86 m.
- Inlet set uniform; fully-developed centerline expected at outlet for verification.
- Axisymmetric modeled with wedge (5 deg).
- No heat transfer (isothermal as paper).

## Reference values
- Centerline velocity fully developed: 1.6423 m/s (Figure 3, analytical 2*Vavg)
- Relative error paper reported ~0.2% on fine mesh

## Local run
```bash
cd case
./Allrun
python3 ../verify.py
```
Expected runtime: <5 min on 4-core.

## Notes
Case designed for GitHub Actions validation against paper analytical. Status UNVALIDATED until CI runs.
