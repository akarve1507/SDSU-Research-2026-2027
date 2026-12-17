"""Shared helpers for the step boxes (DECISIONS P8): config, inputs/outputs, change detection, archiving, README results.
Outputs go to figures/<STEP>/<track>/ (track-independent steps use the folder name 'common')."""
import os, json, hashlib, shutil, datetime, copy
import numpy as np

ROOT = os.environ['RESEARCH_ROOT'] if 'RESEARCH_ROOT' in os.environ else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_BASE = os.environ['RESEARCH_OUT'] if 'RESEARCH_OUT' in os.environ else os.path.join(ROOT, 'figures')
STEPS_DIR = os.path.join(ROOT, 'research_steps')

def load_config(path=None):
    import yaml
    with open(path or os.path.join(STEPS_DIR, 'config', 'tracks.yaml')) as f:
        return yaml.safe_load(f)

def track_cfg(cfg, track):
    """common settings + this track's settings."""
    c = copy.deepcopy(cfg['common']); c['track'] = track
    if track != 'common':
        t = copy.deepcopy(cfg['tracks'][track])
        plug = dict(c.get('plugins') or {}); plug.update(t.pop('plugins', None) or {})   # plug-in choices: common + track (DECISIONS P41)
        c.update(t); c['plugins'] = plug
        if 'temperature' in plug and 'temperature_model' not in c:   # a new track may name only the temperature plug-in
            import sys
            if STEPS_DIR not in sys.path: sys.path.insert(0, STEPS_DIR)
            from plugins import registry
            c['temperature_model'] = registry.get('temperature', plug['temperature']).MODEL_ID
    return c

def out_dir(step, track):
    d = os.path.join(OUT_BASE, step, track); os.makedirs(d, exist_ok=True); return d

def read_results(step, track):
    with open(os.path.join(OUT_BASE, step, track, 'results.json')) as f:
        return json.load(f)

def to_jsonable(x):
    if isinstance(x, dict): return {k: to_jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return [to_jsonable(v) for v in x]
    if isinstance(x, (np.floating,)): return float(x)
    if isinstance(x, (np.integer,)): return int(x)
    if isinstance(x, np.ndarray): return x.tolist()
    return x

def write_results(step, track, results, manifest):
    d = out_dir(step, track)
    with open(os.path.join(d, 'results.json'), 'w') as f: json.dump(to_jsonable(results), f, indent=2)
    with open(os.path.join(d, 'manifest.json'), 'w') as f: json.dump(manifest, f, indent=2)

def read_manifest(step, track):
    p = os.path.join(OUT_BASE, step, track, 'manifest.json')
    return json.load(open(p)) if os.path.exists(p) else None

def file_hash(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''): h.update(chunk)
    return h.hexdigest()

def fingerprint(step_code_path, settings, input_fps, input_files=(), plugin_files=(), plugin_settings=None, plugin_names=None):
    """Hash of the step's code, the shared helpers, run.py (except its ORDER line), the settings it reads, the fingerprints of its inputs,
    the CONTENT of its input files (data file for S01; earlier steps' output files, except manifest.json) and (DECISIONS P41)
    the source files, settings sections and chosen names of the plug-ins it uses, so editing a plug-in, or switching a role to
    another plug-in (even one in the same file), reruns that step and every later step."""
    h = hashlib.sha256()
    for p in (step_code_path, os.path.join(STEPS_DIR, 'common.py')):
        h.update(open(p, 'rb').read())
    for p in plugin_files:
        h.update(os.path.relpath(p, STEPS_DIR).encode()); h.update(open(p, 'rb').read())
    if plugin_settings: h.update(json.dumps(plugin_settings, sort_keys=True, default=str).encode())
    if plugin_names: h.update(b'plugins:' + json.dumps(plugin_names, sort_keys=True, default=str).encode())
    # run.py without its ORDER line (any line starting with ORDER), so adding a new step at the end does not rerun the earlier ones
    h.update(b''.join(l for l in open(os.path.join(STEPS_DIR, 'run.py'), 'rb') if not l.startswith(b'ORDER')))
    h.update(json.dumps(settings, sort_keys=True).encode())
    for fp in input_fps: h.update(fp.encode())
    for p in sorted(input_files): h.update(os.path.basename(p).encode()); h.update(file_hash(p).encode())
    return h.hexdigest()[:16]

def rel(path):
    """Path relative to the repo root (manifests must work on any computer)."""
    return os.path.relpath(path, ROOT) if path else path

def archive_outputs(step, track):
    """Never delete: move existing outputs to figures/<step>/archive/<date>_<track>_<old fingerprint>/."""
    d = os.path.join(OUT_BASE, step, track)
    if not os.path.isdir(d) or not os.listdir(d): return None
    old = read_manifest(step, track) or {}
    stamp = datetime.datetime.now().strftime('%Y-%m-%d_%H%M%S')
    dest = os.path.join(OUT_BASE, step, 'archive', f"{stamp}_{track}_{old.get('fingerprint', 'unknown')}")
    os.makedirs(os.path.dirname(dest), exist_ok=True); shutil.move(d, dest); return dest

def fill_readme(step, tracks):
    """Replace the block between the RESULTS markers in research_steps/<step>/README.md with tables from results.json."""
    path = os.path.join(STEPS_DIR, step, 'README.md')
    if not os.path.exists(path): return
    text = open(path).read(); a, b = '<!-- RESULTS:START -->', '<!-- RESULTS:END -->'
    if a not in text or b not in text: return
    lines = []
    folder = os.path.join(OUT_BASE, step)
    found = sorted(d for d in os.listdir(folder) if d != 'archive' and os.path.exists(os.path.join(folder, d, 'results.json'))) if os.path.isdir(folder) else []
    for t in found:                                  # every track that has results (not only the tracks run now)
        p = os.path.join(OUT_BASE, step, t, 'results.json')
        if not os.path.exists(p): continue
        res = json.load(open(p)); man = read_manifest(step, t) or {}
        lines.append(f"**Track `{t}`** (run {man.get('run_at', '?')}, fingerprint `{man.get('fingerprint', '?')}`)\n")
        lines.append('| Result | Value |'); lines.append('|---|---|')
        for k, v in res.get('summary', {}).items():
            esc = lambda x: str(x).replace('|', '\\|')
            shown = f'{v:,}' if isinstance(v, int) and not isinstance(v, bool) else v   # whole numbers with thousands commas
            lines.append(f'| {esc(k)} | {esc(shown)} |')
        lines.append('')
    new = text.split(a)[0] + a + '\n' + '\n'.join(lines) + '\n' + b + text.split(b)[1]
    open(path, 'w').write(new)
