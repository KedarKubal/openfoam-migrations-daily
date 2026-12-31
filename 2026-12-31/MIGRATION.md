# Migration: 2D Laminar Flow across Square Cylinder under Strong Blockage

**Paper**: 2D Temperature Analysis of Energy and Exergy Characteristics of Laminar Steady Flow across a Square Cylinder under Strong Blockage  
**Authors**: M. Ozgun Korukcu  
**Year**: 2015  
**Link**: https://www.mdpi.com/1099-4300/17/5/3124  
**Original tool**: ANSYS-CFX v14.0

## Mapping table

| Paper parameter | OpenFOAM equivalent | Location |
|-----------------|---------------------|----------|
| Solver | simpleFoam (steady incompressible) | Allrun / controlDict |
| Turbulence | laminar | constant/turbulenceProperties |
| Mesh | blockMesh multi-block around square | system/blockMeshDict |
| BC inlet | fixedValue U=(0.015 0 0) | 0/U |
| BC outlet | zeroGradient U, fixedValue p=0 | 0/U, 0/p |
| BC walls (channel + cylinder) | noSlip | 0/U |
| Schemes | steadyState, linearUpwind | system/fvSchemes |
| Linear solvers | GAMG for p, smoothSolver for U | system/fvSolution |
| Iterations | 500 | system/controlDict |
| Probes | probes functionObject for U | system/controlDict |

## Assumptions (paper silent or simplified)

- Mesh coarsened to ~ few thousand cells for CI runtime <15 min; paper used 2.6 million elements.
- Uniform inlet velocity approximating fully developed (paper uses parabolic).
- No energy equation (paper includes heat transfer and exergy; migration focuses on momentum for runtime).
- Standard air nu=1.5e-5 m²/s; Re_B=40 with B=0.04 m implies U=0.015 m/s.
- Domain: -0.1 to 0.25 m in x, 0 to 0.05 m in y (H=0.05 m).
- 2D with empty front/back.
- Probe at (0.02, 0.025, 0.005) for front-face velocity ratio.

## Reference values to reproduce

1. Streamwise velocity ratio u/Uo ≈ 0.86 on front surface at Re=40 (interpolated from abstract values 0.840 at Re=10 to 0.879 at Re=50).

## Local run instructions

```bash
cd case
chmod +x Allrun Allclean
./Allrun
# Then from parent:
python3 ../verify.py
```

Expected runtime on 4-core: ~2-5 min for 500 iterations.

## Expected runtime
<15 min on CI runner.
