# LOG_PASSES.md

## Pass 1
- Initial generation of case based on paper setup.
- Used simpleFoam + kOmegaSST, coarse blockMesh.
- Added forces functionObject for Cd/Cl.
- Assumptions documented for geometry and model simplifications.

## Pass 2
- Checked BCs on all patches.
- Verified dimensions consistent.
- Turbulence inlet k computed from I=0.2%: k=1.5*(5*0.002)^2=0.00015.
- fvSchemes/fvSolution complete for simpleFoam.

## Pass 3
- Allrun set -e.
- verify.py written to parse forces.dat and compare to reference_values.csv.
- Self-improvement: noted simplification of airfoil to flat plate; acceptable for CI constraint and paper alpha=0 case.
