"""Quick check that every notebook in notebooks/ runs from the repo files.

Runs each notebook's code cells in order (outside Colab), with:
  - Colab's file upload replaced by the dataset in data/
  - plots saved to a temporary folder instead of shown
  - FAST mode (default): fewer training iterations / runs / paths, so it finishes quickly
Usage (from the repo root):
  python tools/verify_notebooks.py            # fast check of all notebooks
  python tools/verify_notebooks.py --full     # full settings (slow, ~1-2 h on CPU)
  python tools/verify_notebooks.py notebooks/03_mosquito_combined/Mosquito_temperature_model.ipynb
"""
import json, sys, os, re, time, types, traceback, tempfile, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'dhaka_weather_dengue_2022_2024.xlsx')
FULL = '--full' in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith('--')]
NOTEBOOKS = args or sorted(p for p in glob.glob(os.path.join(ROOT, 'notebooks', '*', '*.ipynb')) if '/archive/' not in p)   # all notebook folders (was only 0*, which skipped 10, 11 and the S* step notebooks)

# fake google.colab.files.upload -> the dataset in data/
colab = types.ModuleType('google.colab'); files = types.ModuleType('files')
files.upload = lambda: {DATA: b''}
colab.files = files
google = types.ModuleType('google'); google.colab = colab
sys.modules.update({'google': google, 'google.colab': colab, 'google.colab.files': files})

if not FULL: os.environ['RESEARCH_QUICK'] = '1'   # step boxes with long runs use reduced settings in fast mode
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

FAST_SUBS = [  # (regex, replacement) applied to code in fast mode only
    (r'\bITERS(_L)?\s*=\s*\d+', lambda m: m.group(0).split('=')[0] + '= 40'),
    (r'\bN_RUNS(_L)?\s*=\s*\d+', lambda m: m.group(0) if int(m.group(0).split('=')[1]) > 10
                                             else m.group(0).split('=')[0] + '= 2'),
    (r'\bEVAL_EVERY\s*=\s*\d+', lambda m: 'EVAL_EVERY = 20'),
    (r'M_per_day\s*=\s*2000', lambda m: 'M_per_day=50'),
    (r'\bM_MC\s*=\s*\d+', lambda m: m.group(0).split('=')[0] + '= 50'),
]

def run(nb_path):
    nb = json.load(open(nb_path))
    cells = [c for c in nb['cells'] if c['cell_type'] == 'code']
    out_dir = tempfile.mkdtemp(prefix='verify_')
    n_fig = [0]
    def show(*a, **k):
        plt.savefig(os.path.join(out_dir, f'fig{n_fig[0]}.png'), dpi=50); plt.close('all'); n_fig[0] += 1
    plt.show = show
    ns = {'__name__': '__main__'}
    for m in [m for m in sys.modules if m == 'plugins' or m.startswith('plugins.')]:
        del sys.modules[m]                         # each step notebook writes its own research_steps/plugins/ (DECISIONS P41): load it fresh
    cwd = os.getcwd(); os.chdir(out_dir)
    t0 = time.time(); errors = []
    for i, c in enumerate(cells):
        src = ''.join(c['source'])
        if src.startswith('%%writefile'):          # write the file, as Jupyter would (step notebooks, DECISIONS P8)
            target = src.splitlines()[0].split(None, 1)[1].strip()
            os.makedirs(os.path.dirname(target) or '.', exist_ok=True)
            open(target, 'w').write(src.split('\n', 1)[1] if '\n' in src else '')
            continue
        src = '\n'.join(l for l in src.splitlines() if not l.strip().startswith(('!', '%')))
        if not FULL:
            for pat, rep in FAST_SUBS:
                src = re.sub(pat, rep, src)
        try:
            exec(compile(src, f'{os.path.basename(nb_path)}[cell {i}]', 'exec'), ns)
        except Exception as e:
            errors.append((i, f'{type(e).__name__}: {e}'))
            traceback.print_exc(limit=2)
    os.chdir(cwd)
    return errors, n_fig[0], time.time() - t0, out_dir

if __name__ == '__main__':
    all_ok = True
    for nb in NOTEBOOKS:
        print(f'\n=== {os.path.relpath(nb, ROOT)}  ({"full" if FULL else "fast"} mode)', flush=True)
        errors, nfig, secs, d = run(nb)
        status = 'OK' if not errors else f'{len(errors)} ERROR(S)'
        print(f'--> {status}: {nfig} figures, {secs:.0f} s, figures in {d}')
        for i, e in errors: print(f'    cell {i}: {e}')
        all_ok &= not errors
    print('\nALL NOTEBOOKS OK' if all_ok else '\nSOME NOTEBOOKS FAILED')
    sys.exit(0 if all_ok else 1)
