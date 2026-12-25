# GVU Passes

Pass 1: Initial generation of dictionaries.
- Fixed missing turbulenceProperties.
- Added forceCoeffs function object.

Pass 2: BC consistency check.
- Ensured all patches have BCs for U, p, T.

Pass 3: Units and schemes.
- Verified dimensions, added div schemes for all terms.

Lessons from prior: Avoid missing inlet k/epsilon if turbulent (not here); use set -e in Allrun.
