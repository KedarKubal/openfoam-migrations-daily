# Migration: Sudden Expansion-Contraction Channel (Yang et al. 2024)

## Paper
- Title: Nonlinear Phenomena of Fluid Flow in a Bioinspired Two-Dimensional Geometric Symmetric Channel with Sudden Expansion and Contraction
- Authors: Liquan Yang, Mo Yang, Weijia Huang
- Year: 2024
- Link: https://www.mdpi.com/2227-7390/12/4/553
- Proprietary tool: Ansys Fluent 2020 R2

## Mapping
| Paper | OpenFOAM |
|-------|----------|
| Ansys Fluent SIMPLE, QUICK | simpleFoam, linearUpwind |
| Laminar | laminar |
| Unstructured mesh ~60k | blockMesh structured ~ few k cells |
| Inlet U=2/3 U0, walls no-slip, outlet zeroGrad | same |
| Re=U0 H/nu | nu=U0 H /Re |

## Assumptions
- Geometry lengths L1=L2=60h approximated with H=1, h=1/6, Lo=1.78
- Re=100 < Rec1 for steady symmetric
- Mesh coarser than paper for CI speed
- Reference U_at_expansion_center ~1.0 (U0), U_mid ~0.8 from expected profiles

## Reference values
- U at expansion center (point O): ~1.0 (by definition of U0)
- U at mid channel center: ~0.8 (from velocity profile descriptions in Fig. 4 for nearby Re)

## Local run
cd case; ./Allrun
Expected runtime: <5 min on 4-core
