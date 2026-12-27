# Pass log

## Pass 1
Initial generation: standard buoyantBoussinesqSimpleFoam cavity setup matching paper BCs and laminar water properties. Function object for monitoring. 

## Pass 2
Verified BCs on all patches, dimensions consistent, schemes for U/T. Added set -e to Allrun.

## Pass 3
Updated reference to literature Nu for Ra=1e5 Pr=7. Confirmed no repeat of prior lid-driven or BFS cases.
