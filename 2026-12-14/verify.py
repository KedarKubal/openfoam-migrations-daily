#!/usr/bin/env python3
import csv, os, sys, glob

def find_probe_value(probe_dir, field, probe_idx, component=0):
    # Simple parser for probes output
    for f in glob.glob(os.path.join(probe_dir, '**', field), recursive=True):
        try:
            with open(f) as fh:
                lines = fh.readlines()
                if lines:
                    # Last line typically has values
                    vals = lines[-1].strip().split()
                    if len(vals) > probe_idx + 1 + component:
                        return float(vals[probe_idx + 1 + component])
        except:
            pass
    return None

def main():
    ref_path = 'reference/reference_values.csv'
    post_path = 'case/postProcessing'
    with open(ref_path) as f:
        reader = csv.DictReader(f)
        refs = list(reader)
    all_pass = True
    for r in refs:
        q = r['quantity']
        exp = float(r['expected'])
        tol = float(r['tolerance'])
        # Map to probes: first is expansion, second mid
        if 'expansion' in q:
            val = find_probe_value(post_path, 'U', 0, 0)
        else:
            val = find_probe_value(post_path, 'U', 1, 0)
        if val is None:
            print(f'FAIL {q}: no probe data')
            all_pass = False
            continue
        if abs(val - exp) <= tol * abs(exp):
            print(f'PASS {q}: {val:.4f} vs {exp} (tol {tol})')
        else:
            print(f'FAIL {q}: {val:.4f} vs {exp} (tol {tol})')
            all_pass = False
    sys.exit(0 if all_pass else 1)

if __name__ == '__main__':
    main()
