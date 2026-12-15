"""Build the deck and save a screenshot of each slide file (slides 5 onwards).

Run from the repo root:
  python presentations/2026-12-17-proposal/build/preview_slides.py [out_dir] [first_num] [last_num]
Screenshots: <out_dir>/slide_<num>.png at 1920x1080 (reduced motion, so the opening clock is skipped).
Also prints console errors and any text whose box runs outside the slide.
"""
import subprocess, sys, os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[3]
PRES = ROOT / "presentations" / "2026-12-17-proposal"
out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/slide_previews"); out.mkdir(parents=True, exist_ok=True)
lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
hi = int(sys.argv[3]) if len(sys.argv) > 3 else 999
subprocess.run([sys.executable, str(PRES / "build" / "build_opening.py")], check=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1920, "height": 1080}, reduced_motion="reduce")
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.goto("file://" + str(PRES / "sample" / "opening.html"))
    pg.wait_for_timeout(1200)
    n = pg.evaluate("document.querySelectorAll('section.slide').length")
    for _ in range(6):
        pg.keyboard.press("ArrowRight"); pg.wait_for_timeout(250)
    for k in range(n):
        if k: pg.keyboard.press("ArrowRight")
        pg.wait_for_timeout(1500)
        num = pg.evaluate("document.getElementById('num').textContent")
        if num.isdigit() and lo <= int(num) <= hi:
            pg.screenshot(path=str(out / f"slide_{num}.png"))
            bad = pg.evaluate("""(()=>{const s=document.querySelector('section.slide.on'),r=document.getElementById('stage').getBoundingClientRect(),o=[];
              s.querySelectorAll('*').forEach(e=>{const b=e.getBoundingClientRect();if(b.width&&(b.right>r.right+1||b.bottom>r.bottom+1||b.left<r.left-1))o.push(e.tagName+':'+(e.textContent||'').trim().slice(0,30))});return o})()""")
            print(f"slide {num}: saved" + (f"; outside the slide: {bad}" if bad else ""))
    print("console errors:", errs or "none")
