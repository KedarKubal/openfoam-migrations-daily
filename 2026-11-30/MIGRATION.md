# Migration: Numerical Study of Unsteady Flow around a Square Cylinder in Compare with Circular Cylinder

**Paper**: Khademinejad et al., 2015. ANSYS Fluent. Open access: https://www.academia.edu/11394389/Numerical_Study_of_Unsteady_Flow_around_a_Square_Cylinder_in_Compare_with_Circular_Cylinder

## Mapping Table

| Paper Setup | OpenFOAM Equivalent |
|-------------|---------------------|
| Solver: Fluent unsteady laminar | pimpleFoam (laminar) |
| Turbulence: none | laminar |
| Mesh: ~63k cells (Table 1 case II) | blockMesh structured, coarser for CI (~5k cells) |
| Domain: 50D x 20D, center (20D,10D) | same, D=1 |
| Inlet: uniform U | fixedValue (1 0 0) |
| Outlet: zero gradient | zeroGradient / fixedValue p=0 |
| Sides: free slip | slip |
| Cylinder: no-slip | noSlip |
| Schemes: (assumed 2nd order) | Gauss linear, limitedLinear 1 |
| Linear solvers: (assumed) | GAMG, smoothSolver |

## Assumptions (paper silent)

- Fluid: incompressible Newtonian, nu = 0.01 m^{2}/s, U=1 m/s, D=1 m so Re=100 exactly.
- 2D extrusion 0.1 m thickness.
- Mesh coarser than paper's 63k for runtime <15 min on CI; expected qualitative agreement within 10%.
- Time: deltaT=0.005, endTime=40 (several shedding periods; St~0.14 => T~7).
- Forces reference: rho=1, Aref=D*thickness=0.1, Uref=1.
- Cl=0.17 interpreted as approximate peak or rms; verify mean Cd and St.

## Reference values to reproduce (Table 2, square cylinder Re=100)

- Mean Cd = 1.59
- St = 0.142
- Cl = 0.17 (amplitude-like)

## Local run

```bash
cd case
./Allrun
cd ..
python3 verify.py
```

Expected runtime: ~5-10 min on 4-core.
