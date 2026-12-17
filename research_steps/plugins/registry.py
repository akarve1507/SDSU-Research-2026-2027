"""The plug-in registry (DECISIONS P41): one list of every model version, by slot and name.

A plug-in is a class in a file under research_steps/plugins/<slot>/. It is added to the list with the decorator
    @register('temperature', 'one_wave')
and found again with
    get('temperature', 'one_wave')      # the plug-in object
    list_plugins()                      # every registered plug-in: slot, name, file, what it is
Nothing is ever removed from the list: old versions stay registered, so any track can still choose them.
"""
import os, importlib, pkgutil

SLOTS = ['data', 'temperature', 'mosquito', 'learner', 'dengue', 'prepare']
_PLUGINS = {s: {} for s in SLOTS}     # slot -> name -> plug-in object
_LOADED = [False]

def register(slot, name):
    """Class decorator: make one object of the class and put it in the list under (slot, name)."""
    if slot not in _PLUGINS: raise ValueError(f'unknown slot {slot!r}; slots are {SLOTS}')
    def deco(cls):
        old = _PLUGINS[slot].get(name)
        if old is not None:
            # a private copy of the same file (the dengue variants load copies of a file to change it) registers again: keep the first
            if type(old).__name__ == cls.__name__: return cls
            raise ValueError(f'plug-in name {name!r} is used twice in slot {slot!r}')
        for s in SLOTS:
            if name in _PLUGINS[s]: raise ValueError(f'plug-in name {name!r} is already used in slot {s!r}; names must be unique')
        cls.SLOT, cls.NAME, cls.FILE = slot, name, _file_of(cls)
        _PLUGINS[slot][name] = cls()
        return cls
    return deco

def _file_of(cls):
    import sys
    mod = sys.modules.get(cls.__module__)
    return os.path.abspath(mod.__file__) if mod is not None and getattr(mod, '__file__', None) else ''

def load_all():
    """Import every plug-in file once (each file registers its own plug-ins)."""
    if _LOADED[0]: return
    _LOADED[0] = True
    here = os.path.dirname(os.path.abspath(__file__))
    for slot in SLOTS:
        pkg = importlib.import_module(f'plugins.{slot}')
        for m in sorted(pkgutil.iter_modules([os.path.join(here, slot)]), key=lambda m: m.name):
            if not m.name.startswith('_') and m.name != 'base':
                importlib.import_module(f'plugins.{slot}.{m.name}')

def get(slot, name):
    load_all()
    if slot not in _PLUGINS: raise KeyError(f'unknown slot {slot!r}; slots are {SLOTS}')
    if name not in _PLUGINS[slot]:
        raise KeyError(f'no {slot} plug-in called {name!r}; registered: {sorted(_PLUGINS[slot])}')
    return _PLUGINS[slot][name]

def find(name):
    """The plug-in with this name, whatever its slot."""
    load_all()
    for s in SLOTS:
        if name in _PLUGINS[s]: return _PLUGINS[s][name]
    raise KeyError(f'no plug-in called {name!r}; registered: {[(s, n) for s in SLOTS for n in _PLUGINS[s]]}')

def find_by(slot, attr, value):
    """The plug-in of a slot whose attribute `attr` equals `value` (e.g. a temperature model by its MODEL_ID)."""
    load_all()
    hits = [p for p in _PLUGINS[slot].values() if getattr(p, attr, None) == value]
    if len(hits) != 1: raise KeyError(f'{len(hits)} {slot} plug-ins have {attr} = {value!r}')
    return hits[0]

def list_plugins(slot=None):
    load_all()
    out = []
    for s in ([slot] if slot else SLOTS):
        for n, p in _PLUGINS[s].items():
            out.append({'slot': s, 'name': n, 'what': (type(p).__doc__ or '').strip().split('\n')[0],
                        'added': getattr(p, 'ADDED', ''), 'source': getattr(p, 'SOURCE', ''), 'file': p.FILE,
                        'requires': list(getattr(p, 'REQUIRES', [])), 'provides': list(getattr(p, 'PROVIDES', [])),
                        'settings': list(getattr(p, 'SETTINGS', []))})
    return out

def files_of(plugin):
    """Source files a plug-in's results depend on: its own file, its slot's base.py, the registry and context,
    and any EXTRA_FILES it names (paths relative to research_steps/plugins/). Used in the step fingerprint."""
    here = os.path.dirname(os.path.abspath(__file__))
    fs = [plugin.FILE, os.path.join(here, plugin.SLOT, 'base.py'), os.path.join(here, 'registry.py'), os.path.join(here, 'context.py')]
    fs += [os.path.join(here, f) for f in getattr(plugin, 'EXTRA_FILES', [])]
    out = []
    for f in fs:
        f = os.path.abspath(f)
        if os.path.exists(f) and f not in out: out.append(f)
    return out
