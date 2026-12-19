# Migration: Low Reynolds Number Flow in a Channel with Sudden Asymmetric Expansion (VMFL064)

## Paper / Source
- **Title**: Low Reynolds Number Flow in a Channel with Sudden Asymmetric Expansion (Ansys Fluid Dynamics Verification Manual VMFL064)
- **Reference**: B. Armaly, F. Durst, J. Pereira, B. Schönung. “Experimental and theoretical investigation of a backward-facing step”. *Journal of Fluid Mechanics*, Vol 127, pg. 473, 1983
- **Year**: 1983 (verification case in modern Ansys docs)
- **Link**: https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/fbu_vm/Hlp_VMFL064.html
- **Proprietary tool**: Ansys Fluent

## Setup Mapping

| Paper / Ansys Fluent                  | OpenFOAM Equivalent                  | Notes |
|---------------------------------------|--------------------------------------|-------|
| Solver: pressure-based SIMPLE laminar | simpleFoam                           | Steady incompressible |
| Turbulence: laminar                   | simulationType laminar               | No turbulence model |
| Mesh: structured hexahedral           | blockMesh (two blocks)               | Coarse ~ 80x20 + 60x40 for CI speed |
| Inlet: fully developed U=0.288462 m/s | codedFixedValue parabolic profile    | Umax=1.5*Uavg |
| Outlet: pressure = 0                  | fixedValue p=0, zeroGradient U       | |
| Walls: no-slip                        | noSlip                               | |
| Density=1, mu=1.5e-5                  | nu=1.5e-5                            | |
| Re based on D=2*hin =200              | Same                                 | |

## Assumptions (where paper silent or simplified)
- Exact inlet profile not specified beyond "fully developed"; used 2D Poiseuille parabolic.
- Mesh resolution not given; used coarse structured mesh suitable for CI (~15 min max).
- Downstream length 100 mm (≈20 s); assumed sufficient.
- z-thickness 1 mm with empty patches for 2D.
- Steady state reached within 500 iterations.
- Reattachment defined as first location x>0 where bottom wall tau_x changes from negative to positive.

## Reference Values to Reproduce
- Reattachment length Lr / step-height = 4.91 (Ansys Fluent result, Table 38)
- Target experimental Lr / s = 5.0 (Table 38)

Tolerance ±10% unless paper uncertainty larger (none stated).

## Local Run Instructions
```bash
cd case
./Allclean
./Allrun
# Then from parent:
python3 ../verify.py
```
Expected runtime: <5 minutes on 4-core for this mesh.

## Expected Runtime
~1-3 minutes wall-clock on CI runner (OpenFOAM 11).
