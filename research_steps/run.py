"""Run the research steps in order for every track (DECISIONS P8).

A step reruns only if its code, the settings it reads (config/tracks.yaml), the plug-ins it uses (their files and settings;
DECISIONS P41) or any of its inputs changed; then every later step that uses it reruns too.
Before anything runs, every plug-in's REQUIRES is checked against what earlier steps provide (research_steps/plugins/context.py). Old outputs are moved to figures/<step>/archive/ (never deleted).
Usage (from the repo root):
  python research_steps/run.py                 # all steps, all tracks
  python research_steps/run.py --track two_waves
  python research_steps/run.py --force S02_temperature_fit   # reruns S02 and every later step that uses it
"""
import os, sys, json, time, datetime, importlib.util, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
from plugins import context as plugin_context

ORDER = ['S01_data', 'S02_temperature_fit', 'S03_temperature_check', 'S04_mosquito', 'S07_minn_temperature', 'S05_noise_split', 'S06_experiments', 'S08_minn_mosquito', 'S09_dengue_model', 'S09c_dengue_mordecai', 'S09d_dengue_waning', 'S09e_dengue_seed', 'S10_dengue_vs_data']

def load_step(step):
    path = os.path.join(common.STEPS_DIR, step, 'step_code.py')
    spec = importlib.util.spec_from_file_location(step, path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod, path

def check_order(mods):
    """Stop with a clear message if ORDER is not safe: it must be one line (the fingerprint leaves that line out),
    list each step once, and list every step after the steps it uses."""
    lines = [l for l in open(os.path.abspath(__file__)) if l.startswith('ORDER')]
    if len(lines) != 1 or not lines[0].rstrip().endswith(']'): sys.exit('run.py: ORDER must be written on one line')
    if len(set(ORDER)) != len(ORDER): sys.exit(f'run.py: a step is listed twice in ORDER: {ORDER}')
    for i, s in enumerate(ORDER):
        for d in mods[s].DEPENDS:
            if d not in ORDER: sys.exit(f'run.py: {s} uses {d}, which is not in ORDER')
            if ORDER.index(d) > i: sys.exit(f'run.py: {s} uses {d}, so {d} must come before {s} in ORDER')

def inputs_for(dep_steps, track, mods):
    inp, fps, files = {}, [], []
    for d in dep_steps:
        t = track if mods[d].PER_TRACK else 'common'
        man = common.read_manifest(d, t)
        if man is None: raise RuntimeError(f'{d} has no results for track {t}; run it first')
        folder = os.path.join(common.OUT_BASE, d, t)
        inp[d] = {f: os.path.join(folder, f) for f in os.listdir(folder)}
        files += [p for f, p in inp[d].items() if f != 'manifest.json' and os.path.isfile(p)]
        inp[d]['results'] = common.read_results(d, t); fps.append(man['fingerprint'])
    return inp, fps, files

def downstream(steps, mods):
    """the given steps and every later step that uses them, directly or indirectly"""
    out = set(steps)
    for s in ORDER:
        if any(d in out for d in mods[s].DEPENDS): out.add(s)
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--track'); ap.add_argument('--force', nargs='*', default=[])
    a = ap.parse_args()
    cfg = common.load_config(); tracks = [a.track] if a.track else list(cfg['tracks'])
    bad = [t for t in tracks if t not in cfg['tracks']] + [s for s in a.force if s not in ORDER]
    if bad: sys.exit(f'Unknown track or step name: {bad}. Tracks: {list(cfg["tracks"])}; steps: {ORDER}')
    mods = {}; paths = {}
    for s in ORDER: mods[s], paths[s] = load_step(s)
    check_order(mods)
    msgs = []                                         # every plug-in must get the named inputs it REQUIRES (DECISIONS P41)
    for s in ORDER:
        for t in (tracks if mods[s].PER_TRACK else ['common']):
            msgs += [m for m in plugin_context.check_step(s, mods, common.track_cfg(cfg, t), ORDER) if m not in msgs]
    if msgs: sys.exit('run.py: plug-in inputs missing:\n  ' + '\n  '.join(msgs))
    forced = downstream(a.force, mods)               # --force S reruns S and every later step that uses it
    for s in ORDER:
        mod = mods[s]; run_tracks = tracks if mod.PER_TRACK else ['common']
        for t in run_tracks:
            c = common.track_cfg(cfg, t if mod.PER_TRACK else 'common'); c['root'] = common.ROOT
            inp, in_fps, in_files = inputs_for(mod.DEPENDS, t, mods)
            if s == 'S01_data': in_files = [os.path.join(common.ROOT, c['data_file'])]   # notice changes inside the data file
            fp = common.fingerprint(paths[s], mod.settings(c), in_fps, in_files,
                                    plugin_context.plugin_files(mod, c), plugin_context.plugin_settings(mod, c),
                                    plugin_context.plugin_names(mod, c))
            old = common.read_manifest(s, t)
            if old and old.get('fingerprint') == fp and s not in forced:
                print(f'{s} [{t}]: up to date ({fp})'); continue
            moved = common.archive_outputs(s, t)
            out = common.out_dir(s, t); t0 = time.time()
            res = mod.run(c, inp, out)
            man = {'step': s, 'track': t, 'fingerprint': fp, 'settings': mod.settings(c), 'inputs': dict(zip(mod.DEPENDS, in_fps)),
                   'plugins': plugin_context.plugin_names(mod, c),
                   'run_at': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), 'seconds': round(time.time() - t0, 1),
                   'previous_outputs_archived_to': common.rel(moved)}
            common.write_results(s, t, res, man)
            print(f'{s} [{t}]: ran in {man["seconds"]} s ({fp})' + (f'; old outputs archived' if moved else ''))
        common.fill_readme(s, run_tracks)

if __name__ == '__main__':
    main()
