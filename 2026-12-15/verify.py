#!/usr/bin/env python3
"""
Verify OpenFOAM postProcessing probes against paper/Ghia reference values.
Standard library only.
"""
import csv
import os
import sys
from pathlib import Path

REF_CSV = Path(__file__).parent / "reference" / "reference_values.csv"
POST_DIR = Path("case/postProcessing/probes")

def find_latest_probe_file():
    if not POST_DIR.exists():
        return None
    times = sorted([d for d in POST_DIR.iterdir() if d.is_dir()], key=lambda p: float(p.name) if p.name.replace('.','').isdigit() else 0)
    if not times:
        return None
    latest = times[-1]
    u_file = latest / "U"
    if u_file.exists():
        return u_file
    return None

def parse_probe_u(file_path):
    values = []
    with open(file_path) as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            parts = line.split()
            if len(parts) >= 4:
                try:
                    t = float(parts[0])
                    if len(parts) >= 7:
                        ux0 = float(parts[1])
                        uy0 = float(parts[2])
                        ux1 = float(parts[4])
                        uy1 = float(parts[5])
                        values.append((t, ux0, uy0, ux1, uy1))
                except ValueError:
                    continue
    return values

def main():
    if not REF_CSV.exists():
        print("FAIL: reference CSV missing")
        sys.exit(1)

    refs = []
    with open(REF_CSV) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs.append(row)

    probe_file = find_latest_probe_file()
    if not probe_file:
        print("FAIL: no probe output found in postProcessing")
        sys.exit(1)

    data = parse_probe_u(probe_file)
    if not data:
        print("FAIL: could not parse probe data")
        sys.exit(1)

    last = data[-1]
    computed = {
        "u_probe1": last[1],
        "v_probe2": last[5]
    }

    all_pass = True
    for ref in refs:
        q = ref["quantity"]
        ref_val = float(ref["reference"])
        tol = float(ref["tolerance"])
        if q not in computed:
            print(f"FAIL: {q} not computed")
            all_pass = False
            continue
        comp = computed[q]
        rel_err = abs(comp - ref_val) / abs(ref_val) if ref_val != 0 else abs(comp)
        status = "PASS" if rel_err <= tol else "FAIL"
        print(f"{status}: {q} computed={comp:.5f} ref={ref_val:.5f} rel_err={rel_err:.3f} tol={tol}")
        if status == "FAIL":
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
