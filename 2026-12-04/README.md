# 2026-12-04 – 2D Urban Street Canyon (Jandaghian 2018)

OpenFOAM migration of an ANSYS Fluent 16.2 RANS study of flow and pollutant dispersion in an isolated 2-D street canyon (aspect ratio = 1).

- Solver: `simpleFoam` + passive scalar transport
- Turbulence: RNG k-ε
- Mesh: structured multi-block (~4 k cells)
- Reference: inlet U = 2 m/s; leeward concentration higher than windward (qualitative)

See `MIGRATION.md` for full mapping, assumptions and run instructions.
