"""Compare the step results of two runs, number by number (DECISIONS P41 regression check).

For every step and track found in the OLD folder: every value in results.json and every cell of every CSV must be the same
in the NEW folder (numbers equal or within 1e-12 relative; text equal). Timing values (any key or column whose name contains
'seconds') are left out: they are clock times, not results. Fingerprints and run times in manifest.json are not compared;
the manifest's settings are.
Usage:  python tools/compare_results.py OLD_FOLDER [NEW_FOLDER (default figures/)] [--md REPORT.md]
OLD/NEW folders hold <STEP>/<track>/results.json, manifest.json and the CSVs (as figures/ does)."""
import os, sys, json, math
import numpy as np, pandas as pd

RTOL = 1e-12

def skip(name):
    return 'seconds' in str(name)

def same_number(a, b):
    if isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b): return True
    if a == b: return True
    return abs(a - b) <= RTOL * max(abs(a), abs(b))

def cmp_json(a, b, path, bad, counter):
    if isinstance(a, dict) and isinstance(b, dict):
        ka = [k for k in a if not skip(k)]; kb = [k for k in b if not skip(k)]
        if set(ka) != set(kb): bad.append(f'{path}: keys differ: only old {sorted(set(ka) - set(kb))[:3]}, only new {sorted(set(kb) - set(ka))[:3]}')
        for k in ka:
            if k in b: cmp_json(a[k], b[k], f'{path}/{k}', bad, counter)
        return
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): bad.append(f'{path}: lengths {len(a)} vs {len(b)}'); return
        for i, (x, y) in enumerate(zip(a, b)): cmp_json(x, y, f'{path}[{i}]', bad, counter)
        return
    counter[0] += 1
    num = (int, float)
    if isinstance(a, bool) or isinstance(b, bool) or not (isinstance(a, num) and isinstance(b, num)):
        if a != b: bad.append(f'{path}: {a!r} vs {b!r}')
    elif not same_number(float(a), float(b)):
        bad.append(f'{path}: {a!r} vs {b!r}')

def cmp_csv(pa, pb, name, bad):
    A = pd.read_csv(pa); B = pd.read_csv(pb)
    if list(A.columns) != list(B.columns): bad.append(f'{name}: columns differ'); return 0
    if A.shape != B.shape: bad.append(f'{name}: shape {A.shape} vs {B.shape}'); return 0
    n = 0
    for col in A.columns:
        if skip(col): continue
        a, b = A[col], B[col]; n += len(a)
        if pd.api.types.is_numeric_dtype(a) and pd.api.types.is_numeric_dtype(b):
            x, y = a.to_numpy(float), b.to_numpy(float)
            ok = (np.isnan(x) & np.isnan(y)) | (x == y) | (np.abs(x - y) <= RTOL * np.maximum(np.abs(x), np.abs(y)))
            if not ok.all(): bad.append(f'{name}/{col}: {int((~ok).sum())} cells differ, largest difference {np.nanmax(np.abs(x - y)):.3g}')
        else:
            ok = (a.astype(str) == b.astype(str))
            if not ok.all(): bad.append(f'{name}/{col}: {int((~ok).sum())} text cells differ')
    return n

def compare(old, new):
    rows = []
    for step in sorted(os.listdir(old)):
        if not os.path.isdir(os.path.join(old, step)): continue
        for track in sorted(os.listdir(os.path.join(old, step))):
            fo = os.path.join(old, step, track); fn = os.path.join(new, step, track)
            if not os.path.exists(os.path.join(fo, 'results.json')): continue
            bad, counter, cells = [], [0], 0
            if not os.path.exists(os.path.join(fn, 'results.json')):
                rows.append((step, track, 0, 0, 0, ['no results in the new run'])); continue
            cmp_json(json.load(open(os.path.join(fo, 'results.json'))), json.load(open(os.path.join(fn, 'results.json'))), 'results.json', bad, counter)
            mo, mn = os.path.join(fo, 'manifest.json'), os.path.join(fn, 'manifest.json')
            if os.path.exists(mo) and os.path.exists(mn):
                if json.load(open(mo)).get('settings') != json.load(open(mn)).get('settings'): bad.append('manifest.json: settings differ')
            csvs = sorted(f for f in os.listdir(fo) if f.endswith('.csv'))
            for f in csvs:
                if not os.path.exists(os.path.join(fn, f)): bad.append(f'{f}: missing in the new run'); continue
                cells += cmp_csv(os.path.join(fo, f), os.path.join(fn, f), f, bad)
            rows.append((step, track, counter[0], len(csvs), cells, bad))
    return rows

def report(rows, old, new):
    lines = [f'Old: `{old}`  New: `{new}`  (numbers equal or within {RTOL:g} relative; timing values left out)', '',
             '| Step | Track | results.json values | CSV files | CSV cells | Result |', '|---|---|---|---|---|---|']
    for step, track, nv, nf, nc, bad in rows:
        lines.append(f'| {step} | {track} | {nv:,} | {nf} | {nc:,} | {"PASS" if not bad else "FAIL"} |')
    fails = [(s, t, b) for s, t, _, _, _, b in rows if b]
    lines += ['', f'**{len(rows) - len(fails)} of {len(rows)} PASS**' + ('' if not fails else f', {len(fails)} FAIL')]
    for s, t, b in fails:
        lines.append(f'- {s} [{t}]: ' + '; '.join(b[:5]) + (f' (+{len(b) - 5} more)' if len(b) > 5 else ''))
    return '\n'.join(lines)

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    md = sys.argv[sys.argv.index('--md') + 1] if '--md' in sys.argv else None
    if md in args: args.remove(md)
    old = args[0]; new = args[1] if len(args) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'figures')
    rows = compare(old, new); text = report(rows, old, new); print(text)
    if md: open(md, 'w').write(text + '\n')
    sys.exit(0 if all(not r[5] for r in rows) else 1)
