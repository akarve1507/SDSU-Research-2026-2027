# COMP 797 project proposal, 17 December 2026

Anusha A. Karve · Advisor: Prof. Naveen K. Vaidya · Committee: Prof. Barbara A. Bailey, Prof. Parag Katira

## Final copies for the presentation

| What | File | Notes |
|---|---|---|
| **Presentation deck (final, 24 slides)** | [`sample/deck.html`](sample/deck.html) | Interactive deck to present from: open in a browser, click or use the arrow keys; press **N** for the speaker notes |
| **Presentation deck, PDF copy (final)** | [`sample/deck.pdf`](sample/deck.pdf) | 24 pages, every slide in its final state; for emailing and printing |
| **Speaking script (final, about 45 min)** | [`script/speaking_script.pdf`](script/speaking_script.pdf) | Matches the final deck slide by slide, with the click cues; source [`script/speaking_script.md`](script/speaking_script.md) |

## Other material

| What | File | Status |
|---|---|---|
| Written proposal | [`document/proposal.pdf`](document/proposal.pdf) (source `document/proposal.md`) | Draft, section-by-section review in progress (DECISIONS P40) |
| Professor's review of the deck, 16 Dec | [`prof_review_tracker.md`](prof_review_tracker.md) | What he asked and what was changed (DECISIONS P39) |
| Independent checks | [`checks/`](checks/) | Reports 80–85 cover the 16 Dec work |

## How the deck is built

- Slide files: `build/slides_v2/` (final); working copy `build/slides_draft/`; template `build/deck_template.html`.
- Build: `cd build && SLIDES_DIR=slides_v2 python build_opening.py deck_template.html deck.html` → `sample/deck.html`.
- Older versions and removed slides: `build/archive/`, `build/slides_draft_archive/`, `script/archive/` (never deleted).

- **Final written proposal (for submission):** `document/COMP797_Proposal_Karve.pdf` (built from `document/proposal.md` with `document/build/make_final.sh`).
