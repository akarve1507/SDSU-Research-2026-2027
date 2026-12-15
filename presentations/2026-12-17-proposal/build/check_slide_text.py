"""Spelling check of the text shown on each slide of the opening deck.

Reads build/opening_template.html, takes the visible text of each slide block
(#title, #abstract, #outline, #clock/#legend/#src/#total, #question) and lists any word
not in the English dictionary or the project word list below.
Run: python presentations/2026-12-17-proposal/build/check_slide_text.py
"""
import html
import re
from pathlib import Path

from spellchecker import SpellChecker

PROJECT_WORDS = {"dhaka", "minn", "sdsu", "comp", "vaidya", "karve", "anusha", "naveen", "dghs",
                 "geoboundaries", "thanas", "stochastic", "gantt", "cc", "by", "km"}
T = Path(__file__).with_name("opening_template.html").read_text()
spell = SpellChecker()
spell.word_frequency.load_words(PROJECT_WORDS)

blocks = re.findall(r'<div class="t[^"]*" id="(\w+)">(.*?)</div>\s*(?=<div class="t|<div id=|<canvas id="cv")', T, re.S)
for name, body in blocks:
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body, flags=re.S)
    text = re.sub(r"<img[^>]*>", " ", text)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    words = re.findall(r"[A-Za-z][A-Za-z'\-]*", text)
    bad = sorted({w for w in words for part in w.split("-") if part and part.lower() not in PROJECT_WORDS and spell.unknown([part.lower()])})
    print(f"{name}: {len(words)} words; unknown: {bad if bad else 'none'}")
