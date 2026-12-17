"""The shared context (DECISIONS P41): every named input that earlier steps and slots have made, and the check that each
plug-in gets what it needs.

How it works, in four parts:
1. Each step says what it saves for later steps:  PROVIDES = {'daily_data': 'file:daily_data.csv', ...}
   ('file:<name>' = a file in the step's output folder, read with pandas for .csv; 'results:<key>' = a value in its
   results.json; 'plugin:<role>' = the plug-in chosen for that role in the settings).
   A step may also make names inside itself before it calls its plug-ins:  MAKES = ['minn_problem', ...].
2. Each plug-in says what it needs and what it gives:  REQUIRES = ['daily_data'],  PROVIDES = ['temperature_params'].
3. Before anything runs, check_step() makes sure every REQUIRES name is given by a step the step uses (DEPENDS), by the
   step itself (MAKES) or by a preparation plug-in chosen in the settings (`plugins: prepare: [...]`); a step is given
   only the preparation plug-ins it needs (needed_preparations). If not, it stops with
       learner 'X' needs 'Y', which no earlier slot provides; add a plug-in or a preparation step that provides 'Y'
4. While a step runs, Context(...) gives each plug-in a view with only the names in its REQUIRES (view()).
   Preparation plug-ins are run only when one of their names is asked for.
"""
import os, importlib.util

STEPS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The standard names live in plugins/names.py (outside every fingerprint, so adding one reruns nothing).
from plugins.names import NAMES

def roles_of(c):
    return c.get('plugins', {}) or {}

def resolve_role(c, role):
    """The plug-in (or list of plug-ins) chosen in the settings for a role, e.g. 'temperature' or 'learner_temperature_part_b'."""
    from plugins import registry
    names = roles_of(c).get(role)
    if names is None: raise KeyError(f"settings: no plug-in chosen for '{role}' (add it under plugins: in research_steps/config/tracks.yaml)")
    if isinstance(names, (list, tuple)): return [registry.find(n) for n in names]
    return registry.find(names)

def plugins_of_step(mod, c, mode=None):
    """(role, plug-in) pairs a step uses: its USES roles, then the preparation plug-ins it needs (needed_preparations).
    mode 'run' = called with a context (REQUIRES checked), 'code' = functions only."""
    out = []
    for role, m in getattr(mod, 'USES', {}).items():
        if mode and m != mode: continue
        p = resolve_role(c, role)
        for q in (p if isinstance(p, list) else [p]): out.append((role, q))
    for q in needed_preparations(mod, c): out.append(('prepare', q))
    return out

def prepare_plugins(c):
    from plugins import registry
    return [registry.get('prepare', n) for n in roles_of(c).get('prepare', []) or []]

def _given_by_step(mod):
    """Names a step can give without preparation plug-ins: PROVIDES of the steps in its DEPENDS and its own MAKES."""
    have = set(getattr(mod, 'MAKES', []))
    for d in getattr(mod, 'DEPENDS', []): have.update(_provides_of(d))
    return have

def needed_preparations(mod, c):
    """Only the chosen preparation plug-ins this step actually needs: those that make a name one of its 'run' plug-ins
    REQUIRES (and that nothing else gives it), then, in turn, those that make what those preparation plug-ins need.
    A preparation plug-in that a step does not need is not checked for it and is not part of its fingerprint."""
    preps = prepare_plugins(c)
    if not preps: return []
    have = _given_by_step(mod); want = []
    for role, m in getattr(mod, 'USES', {}).items():
        if m != 'run': continue
        p = resolve_role(c, role)
        for q in (p if isinstance(p, list) else [p]):
            want += [r for r in getattr(q, 'REQUIRES', []) if r not in have and r not in want]
    out = []
    while want:
        r = want.pop(0)
        for p in preps:
            if r in p.PROVIDES and p not in out:
                out.append(p)
                want += [x for x in p.REQUIRES if x not in have and x not in want]
    return [p for p in preps if p in out]          # in the order of the settings

def plugin_files(mod, c):
    """Source files of every plug-in the step uses (for the fingerprint)."""
    from plugins import registry
    fs = []
    for _, p in plugins_of_step(mod, c):
        for f in registry.files_of(p):
            if f not in fs: fs.append(f)
    return fs

def plugin_settings(mod, c):
    """The settings sections of the plug-ins a step uses (for the fingerprint)."""
    out = {}
    for _, p in plugins_of_step(mod, c):
        for k in getattr(p, 'SETTINGS', []): out[k] = c.get(k)
    return out

def plugin_names(mod, c):
    """The plug-ins chosen for each role the step uses, and the preparation plug-ins it needs (for the fingerprint and the
    manifest): switching a role to another plug-in, even one in the same file, reruns the step."""
    out = {}
    for role in getattr(mod, 'USES', {}):
        out[role] = roles_of(c).get(role)
    preps = needed_preparations(mod, c)
    if preps: out['prepare'] = [p.NAME for p in preps]
    return out

def available_names(step, mods, c):
    """Names a step can give its plug-ins: PROVIDES of the steps it uses, its own MAKES, and the preparation plug-ins it needs."""
    mod = mods[step]; have = {}
    for d in mod.DEPENDS:
        for n in getattr(mods[d], 'PROVIDES', {}): have[n] = d
    for n in getattr(mod, 'MAKES', []): have[n] = step
    grew = True; preps = needed_preparations(mod, c)
    while grew:                                   # preparation plug-ins whose own needs are met add their names
        grew = False
        for p in preps:
            if all(r in have for r in p.REQUIRES):
                for n in p.PROVIDES:
                    if n not in have: have[n] = f"prepare '{p.NAME}'"; grew = True
    return have

def check_step(step, mods, c, order):
    """Messages for every REQUIRES name that nothing gives this step (empty list = all fine). Checks the step's 'run'
    plug-ins and the preparation plug-ins it needs; a misspelt plug-in name gives a message too, not a Python error."""
    try:
        run_plugins = plugins_of_step(mods[step], c, mode='run'); all_plugins = plugins_of_step(mods[step], c)
    except KeyError as e:
        return [f'{step}: ' + str(e.args[0] if e.args else e)]
    have = available_names(step, mods, c); msgs = []
    for role, p in run_plugins:
        for r in getattr(p, 'REQUIRES', []):
            if r in have: continue
            msg = f"{p.SLOT} '{p.NAME}' needs '{r}', which no earlier slot provides; add a plug-in or a preparation step that provides '{r}'"
            earlier = [s for s in order[:order.index(step)] if r in getattr(mods[s], 'PROVIDES', {})]
            if earlier: msg += f" (step {earlier[0]} saves '{r}': add {earlier[0]} to DEPENDS of {step})"
            msgs.append(f'{step}: ' + msg)
    for _, p in all_plugins:
        for r in getattr(p, 'REQUIRES', []):
            if r not in NAMES: msgs.append(f"{step}: {p.SLOT} '{p.NAME}' needs '{r}', which is not a standard name; add one line for it to NAMES in research_steps/plugins/names.py")
    return msgs

_STEP_MODS = {}
def _provides_of(step):
    if step not in _STEP_MODS:
        path = os.path.join(STEPS_DIR, step, 'step_code.py')
        spec = importlib.util.spec_from_file_location(f'{step}_provides', path); m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m); _STEP_MODS[step] = getattr(m, 'PROVIDES', {})
    return _STEP_MODS[step]

class Context:
    """Named inputs for one step and track. ctx['daily_data'] loads the saved file once; ctx.add(name, value) adds a
    name the step makes itself; ctx.view(plugin) gives a plug-in only the names it REQUIRES."""
    def __init__(self, c, inputs, step, depends):
        self.c, self.inputs, self.step = c, inputs, step; self._val = {}; self._src = {}
        for d in depends:
            for n, where in _provides_of(d).items(): self._src[n] = (d, where)
        self._prep = {n: p for p in prepare_plugins(c) for n in p.PROVIDES}

    def add(self, name, value):
        self._val[name] = value

    def __contains__(self, name):
        return name in self._val or name in self._src or name in self._prep

    def __getitem__(self, name):
        if name in self._val: return self._val[name]
        if name in self._src:
            d, where = self._src[name]; kind, what = where.split(':', 1)
            if kind == 'file':
                p = self.inputs[d][what]
                if p.endswith('.csv'):
                    import pandas as pd; v = pd.read_csv(p)
                else: v = p
            elif kind == 'results': v = self.inputs[d]['results'][what]
            elif kind == 'plugin': v = resolve_role(self.c, what)
            else: raise ValueError(where)
            self._val[name] = v; return v
        if name in self._prep:
            p = self._prep[name]; made = p.make(self.view(p), self.c)
            for n, v in made.items(): self._val[n] = v
            return self._val[name]
        raise KeyError(f"'{name}' is not in the context of {self.step}; add a plug-in or a preparation step that provides '{name}'")

    def view(self, plugin):
        return View(self, plugin)

class View:
    """What one plug-in may read: only the names in its REQUIRES."""
    def __init__(self, ctx, plugin):
        self._ctx, self._p = ctx, plugin
    def __getitem__(self, name):
        if name not in getattr(self._p, 'REQUIRES', []):
            raise KeyError(f"{self._p.SLOT} '{self._p.NAME}' asked for '{name}' but does not list it in REQUIRES")
        return self._ctx[name]
    def __contains__(self, name):
        return name in getattr(self._p, 'REQUIRES', []) and name in self._ctx
