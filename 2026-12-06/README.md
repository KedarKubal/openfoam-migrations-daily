# 2026-12-06: Laminar Flat Plate Heat Transfer Migration

Migrated from ANSYS Fluent R18.1 to OpenFOAM (buoyantBoussinesqSimpleFoam, laminar).

See MIGRATION.md for mapping, assumptions and reference values (Nu_avg and local Nu from paper Tables 2 and 3).

Run:
```
cd case && ./Allrun
python3 ../verify.py
```
