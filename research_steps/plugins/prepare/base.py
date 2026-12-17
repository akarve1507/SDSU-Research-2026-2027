"""Preparation slot contract (DECISIONS P41): small feature builders that turn names already in the context into a new
named input that a new plug-in needs (for example 'weekly_cases' from 'daily_data'). A new requirement then becomes one
small preparation plug-in plus one line in the settings (`plugins: prepare: [name]`) instead of a change to an existing step.

make(view, c) RETURNS a dict with exactly the names in PROVIDES. It is run only when a plug-in asks for one of them.
"""
from abc import ABC, abstractmethod

class Preparation(ABC):
    REQUIRES = []
    PROVIDES = []
    SETTINGS = []
    ADDED = ''; SOURCE = ''

    @abstractmethod
    def make(self, view, c): ...
