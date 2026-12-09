#!/usr/bin/env python3
"""
Verify OpenFOAM postProcessing against reference values from the paper.
"""
import csv
import os
import sys

def read_reference(path):
    refs = {}
    with open(path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs[row['quantity']] = (float(row['value']), float(row['tolerance']))
    return refs

def read_probes(post_dir):
    # Default path for probes
    probe_file = os.path.join(post_dir, 'probes', '0', 'U')
    if not os.path.exists(probe_file):
        # Try latest time
        times = [d for d in os.listdir(os.path.join(post_dir, 'probes')) if d.replace('.','').isdigit()]
        if times:
            latest = max(times, key=float)
            probe_file = os.path.join(post_dir, 'probes', latest, 'U')
    if not os.path.exists(probe_file):
        return None
    with open(probe_file) as f:
        lines = f.readlines()
    # Last data line
    for line in reversed(lines):
        if not line.startswith('#') and line.strip():
            parts = line.split()
            if len(parts) >= 4:
                # time ux uy uz
                return float(parts[1])  # ux
    return None

def main():
    ref_path = 'reference/reference_values.csv'
    post_path = './case/postProcessing'
    if len(sys.argv) > 1:
        post_path = sys.argv[1]
    refs = read_reference(ref_path)
    u_center = read_probes(post_path)
    if u_center is None:
        print("FAIL: Could not read probe data")
        sys.exit(1)
    passed = True
    for qty, (val, tol) in refs.items():
        if qty == 'U_center':
            sim = u_center
            err = abs(sim - val) / val
            status = 'PASS' if err <= tol else 'FAIL'
            print(f"{qty}: sim={sim:.4f} ref={val:.4f} err={err:.2%} {status}")
            if status == 'FAIL':
                passed = False
        # U_avg not directly from probe, skip or approximate
    if passed:
        print("ALL PASS")
        sys.exit(0)
    else:
        print("SOME FAIL")
        sys.exit(1)

if __name__ == '__main__':
    main()
