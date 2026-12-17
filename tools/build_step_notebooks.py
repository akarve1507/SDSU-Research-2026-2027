"""Build one Colab notebook per research step (DECISIONS P8), saved WITH outputs.
Each notebook shows the real code as normal, readable cells: one %%writefile cell per file
(config, shared helpers, the plug-in files in research_steps/plugins/ (DECISIONS P41), and every step the chosen step
depends on), then a cell that loads each file
as its own module (so steps that use the same names stay separate) and runs them for every track.
Output: notebooks/<STEP>/<STEP>.ipynb.   Usage: python tools/build_step_notebooks.py [--no-run]"""
import os, sys, shutil, tempfile, subprocess
import nbformat as nbf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'research_steps'))
import run as runner

HEAVY = ['S05_noise_split', 'S06_experiments', 'S07_minn_temperature', 'S08_minn_mosquito']   # steps whose full run takes long: the saved notebook shows a reduced-settings check run

def chain(step, mods):
    need, todo = [], [step]
    while todo:
        s = todo.pop()
        if s not in need: need.append(s); todo += mods[s].DEPENDS
    return [s for s in runner.ORDER if s in need]

def plugin_files():
    """Every plug-in code file (relative to research_steps/), the package files first; tests are left out."""
    base = os.path.join(ROOT, 'research_steps')
    out = []
    for d, _, fs in os.walk(os.path.join(base, 'plugins')):
        if '__pycache__' in d: continue
        for f in fs:
            if f.endswith('.py') and f != 'test_contracts.py': out.append(os.path.relpath(os.path.join(d, f), base))
    return sorted(out, key=lambda f: (f.count(os.sep), not f.endswith('__init__.py'), f))

def build(step, mods):
    steps = chain(step, mods)
    readme = open(os.path.join(ROOT, 'research_steps', step, 'README.md')).read()
    purpose = readme.split('## 1. Purpose')[1].split('##')[0].strip()
    rd = lambda *p: open(os.path.join(ROOT, *p)).read()
    cells = [nbf.v4.new_markdown_cell(
        f"# {step}\n\n{purpose}\n\nBuilt automatically by `tools/build_step_notebooks.py` from `research_steps/`: edit the code there and rebuild, not here. "
        f"The cells below are copies of the repo files; running them runs {', '.join(steps)} for every track."
        + (f"\n\nThe saved outputs below come from a check run with reduced settings (environment variable RESEARCH_QUICK=1). Without it, the notebook runs the full settings; the full results are in `figures/{step}/`." if step in HEAVY else ''))]
    plug = plugin_files()
    pdirs = sorted({os.path.dirname(f) for f in plug})
    cells.append(nbf.v4.new_code_cell("# Make the folders the next cells write into\nimport os\n"
        + "\n".join(f"os.makedirs('research_steps/{d}', exist_ok=True)" for d in ['config'] + pdirs + steps)))
    cells.append(nbf.v4.new_code_cell("%%writefile research_steps/config/tracks.yaml\n" + rd('research_steps', 'config', 'tracks.yaml')))
    cells.append(nbf.v4.new_code_cell("%%writefile research_steps/common.py\n" + rd('research_steps', 'common.py')))
    for f in plug:                                    # the plug-ins (DECISIONS P41)
        cells.append(nbf.v4.new_code_cell(f"%%writefile research_steps/{f}\n" + rd('research_steps', f)))
    for s in steps:
        cells.append(nbf.v4.new_code_cell(f"%%writefile research_steps/{s}/step_code.py\n" + rd('research_steps', s, 'step_code.py')))
    cells.append(nbf.v4.new_code_cell(
        "# Data: in Colab choose dhaka_weather_dengue_2022_2024.xlsx; outside Colab put it in ./data/\n"
        "import os, shutil\nos.makedirs('data', exist_ok=True)\n"
        "try:\n    from google.colab import files\n    uploaded = files.upload(); src = list(uploaded.keys())[0]\n"
        "    dest = os.path.join('data', 'dhaka_weather_dengue_2022_2024.xlsx')\n"
        "    if os.path.abspath(src) != os.path.abspath(dest): shutil.copy(src, dest)\n"
        "except ImportError:\n    pass\n"
        "os.environ['RESEARCH_ROOT'] = os.getcwd(); os.environ['RESEARCH_OUT'] = os.path.join(os.getcwd(), 'outputs')"))
    cells.append(nbf.v4.new_code_cell(
        "# Load each file as its own module and run the steps in order for every track\n"
        "import importlib.util, json, sys\nsys.path.insert(0, 'research_steps')\n"
        "def load(name, path):\n    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m\n"
        "common = load('common', 'research_steps/common.py')\ncfg = common.load_config('research_steps/config/tracks.yaml')\n"
        f"STEPS = [load(s, f'research_steps/{{s}}/step_code.py') for s in {steps!r}]\n"
        "for mod in STEPS:\n"
        "    for t in (list(cfg['tracks']) if mod.PER_TRACK else ['common']):\n"
        "        c = common.track_cfg(cfg, t); c['root'] = common.ROOT; inp = {}\n"
        "        for d in mod.DEPENDS:\n"
        "            dep = [m for m in STEPS if m.STEP == d][0]; dt = t if dep.PER_TRACK else 'common'\n"
        "            folder = os.path.join(common.OUT_BASE, d, dt)\n"
        "            inp[d] = {f: os.path.join(folder, f) for f in os.listdir(folder)}; inp[d]['results'] = common.read_results(d, dt)\n"
        "        res = mod.run(c, inp, common.out_dir(mod.STEP, t))\n"
        "        common.write_results(mod.STEP, t, res, {'step': mod.STEP, 'track': t})\n"
        "        print(f'== {mod.STEP} [{t}]'); print(json.dumps(common.to_jsonable(res['summary']), indent=1))"))
    cells.append(nbf.v4.new_code_cell(
        "# Show the figures of this step\nfrom IPython.display import Image, display\nimport glob\n"
        f"for f in sorted(glob.glob(os.path.join(common.OUT_BASE, '{step}', '*', '*.png'))):\n    print(os.path.relpath(f, common.OUT_BASE)); display(Image(filename=f, width=900))"))
    nb = nbf.v4.new_notebook(); nb.cells = cells
    d = os.path.join(ROOT, 'notebooks', step); os.makedirs(d, exist_ok=True)
    path = os.path.join(d, f'{step}.ipynb'); nbf.write(nb, path); return path

def execute(path):
    """Run the notebook in an empty temporary folder (with a copy of the data) and save it with outputs."""
    work = tempfile.mkdtemp(prefix='stepnb_'); os.makedirs(os.path.join(work, 'data'))
    shutil.copy(os.path.join(ROOT, 'data', 'dhaka_weather_dengue_2022_2024.xlsx'), os.path.join(work, 'data'))
    shutil.copy(path, os.path.join(work, 'nb.ipynb'))
    env = dict(os.environ)
    if any(h in path for h in HEAVY): env['RESEARCH_QUICK'] = '1'   # heavy steps: saved notebook = reduced-settings check run
    subprocess.run([sys.executable, '-m', 'jupyter', 'nbconvert', '--to', 'notebook', '--execute', '--inplace',
                    '--ExecutePreprocessor.timeout=3000', os.path.join(work, 'nb.ipynb')], check=True, capture_output=True, env=env)
    shutil.copy(os.path.join(work, 'nb.ipynb'), path); shutil.rmtree(work)

if __name__ == '__main__':
    mods = {s: runner.load_step(s)[0] for s in runner.ORDER}
    for s in runner.ORDER:
        p = build(s, mods)
        if '--no-run' not in sys.argv: execute(p)
        print(p)
