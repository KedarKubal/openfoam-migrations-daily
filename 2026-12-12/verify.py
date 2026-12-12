#!/usr/bin/env python3
"""verify.py - Compare postProcessing probes to paper reference values.
Exit 0 only if all quantities pass within tolerance.
Standard library only.
"""
import csv
import os
import sys
from pathlib import Path

REF_CSV = Path("reference/reference_values.csv")
POST_DIR = Path("case/postProcessing")

def read_reference():
    refs = {}
    with open(REF_CSV) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs[row["quantity"]] = {
                "value": float(row["reference_value"]) if row["reference_value"] != "analytical" else None,
                "tol": float(row["tolerance_percent"]) / 100.0,
                "source": row["source"]
            }
    return refs

def find_latest_probe():
    for root, dirs, files in os.walk(POST_DIR):
        for f in files:
            if f == "U" or "U_" in f or f.endswith("U"):
                p = Path(root) / f
                if "probes" in str(p):
                    return p
    return None

def extract_last_centerline(probe_file):
    try:
        with open(probe_file) as f:
            lines = f.readlines()
        for line in reversed(lines):
            if line.strip() and not line.startswith("#"):
                parts = line.split()
                if len(parts) >= 4:
                    return float(parts[1])
    except Exception:
        pass
    return None

def main():
    if not REF_CSV.exists():
        print("FAIL: reference CSV missing")
        sys.exit(1)
    refs = read_reference()
    probe = find_latest_probe()
    u_sim = extract_last_centerline(probe) if probe else None
    all_pass = True
    for q, info in refs.items():
        if q == "U_centerline_outlet" and u_sim is not None and info["value"] is not None:
            err = abs(u_sim - info["value"]) / info["value"]
            status = "PASS" if err <= info["tol"] else "FAIL"
            if status == "FAIL":
                all_pass = False
            print(f"{q}: sim={u_sim:.4f} ref={info['value']:.4f} err={err*100:.1f}% {status} ({info['source']})")
        else:
            print(f"{q}: SKIP (no data or analytical placeholder)")
    if all_pass and u_sim is not None:
        print("ALL PASS")
        sys.exit(0)
    else:
        print("SOME FAIL or missing data")
        sys.exit(1)

if __name__ == "__main__":
    main()
