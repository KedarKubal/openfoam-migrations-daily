# Migration: Natural Convection in Square Cavity (Water)

**Paper**: Numerical Study of Natural Convection in a Square Cavity Filled with Water  
**Authors**: Ibrahim Sulimieh, Atef Alwaheidi, Noureddine Embarek  
**Year**: 2024  
**Tool**: ANSYS Fluent 2019 R3  
**Link**: ResearchGate / conference proceedings  

## Mapping

| Paper setup | OpenFOAM equivalent |
|-------------|---------------------|
| Solver: pressure-based steady laminar | buoyantBoussinesqSimpleFoam |
| Turbulence: laminar | simulationType laminar |
| Mesh: 2D structured ~40x40 | blockMesh hex 40x40 |
| BC: left hot fixed T, right cold, top/bottom adiabatic | fixedValue / zeroGradient walls |
| Boussinesq buoyancy | beta, TRef in transportProperties |
| Water props: rho=997.1, mu=1e-3, k=0.613, Cp=4179 | nu, Pr derived |

## Assumptions
- Exact L, DeltaT, beta chosen to target Ra≈1e5 (paper silent on exact dimensions)
- Nu_avg reference from literature/typical for Pr~7 Ra=1e5 ≈4.52 (paper shows qualitative increase; no numerical table extracted)
- Steady state reached within 500 iterations
- 2D empty front/back

## Reference values
- Nu_avg on hot wall: 4.52 ±10%

## Local run
```bash
cd case
./Allrun
python3 ../verify.py
```
Expected runtime: <5 min on 4-core.
