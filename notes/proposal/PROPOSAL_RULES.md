# Proposal rules (agreed with Anusha, 14 Dec 2026; DECISIONS P30)

These rules hold for both parts of the COMP 797 proposal: the written document and the presentation (17 Dec 2026; 60-minute slot: 50-minute talk, 10 minutes of questions). Every check (verifier, supervisor) tests the proposal against them.

## A. Outline
A1. The section headings and their order are exactly the CSRC template (`notes/proposal/CSRC_thesis_proposal_template.pdf`): Title and Abstract; Introduction; Problem statement and proposed solution; Objectives (general and specific); Justification and importance; Problem background (Research fields); Software methodology; Feasibility (Time budget, Development stages, Gantt Chart); References. No section is added, renamed, merged or moved.
A2. A section with more than one slide keeps the same heading on each slide; a sub-section shows its parent, for example "Feasibility · Gantt Chart".
A3. The document and the slides use the same headings in the same order. Each section the COMP 797 sheet lists has at least one written paragraph in the document.

## B. Time and person (tense)
B1. The proposal is a plan: the project work is written in the future tense ("we will …").
B2. What the proposal sections ask us to report is written in the past tense ("I did …", "we did …"): the data, the literature read, and the work done so far (step 1 and the first runs of steps 2–4, shown as preliminary results in Problem background). What is still to be done is written in the future tense: completing steps 1–4 and step 5 if time allows (Objectives, Development stages, Gantt Chart). (Anusha, 14 Dec: "what is asked in proposal is past tense, what is to be done is future".)
B3. "I" = Anusha's own work (data preparation, code, runs, figures, writing). "We" = Anusha and Prof. Vaidya together (choices of model and method, meetings, decisions). Never "we" for the reader or the committee.
B4. Step 5 (dengue) is written as conditional: "if steps 1–4 are finished in time, we will …".

## C. In sync with the project
C1. Every number, equation, figure and claim comes from the repository (step-box outputs `figures/<STEP>/<track>/`, READMEs, DECISIONS), and each slide and paragraph records its source in the speaking notes or a source list kept beside the proposal (not on the slide).
C2. Nothing is claimed that the repository does not show. Work that is not done is written as future work, not as done.
C3. Past-tense statements must be true in the repository on the day of the talk; future-tense statements must match the plan (DECISIONS P19, P29, the Gantt chart).
C4. Results are shown with their limits where the READMEs give them (for example, one_wave weaker, step 5 not matching yet).
C5. Before anything is final: verifier, then supervisor, as for all project work (project rules H3, H5, H6 in DECISIONS), also against the professor's requests tracker.

## D. Words
D1. Say "predicted", never "guessed"; the old method name (four-letter acronym) is never written; the method is "MMNN prediction" / MINN as in the repository.
D2. Temperature equations stay in sin/cos form.
D3. The same name for the same thing everywhere: the two temperature models are "one wave" and "two waves" (assumed, Anusha did not choose); mosquito compartments A and M; dengue columns named as in S01.
D4. Plain, simple words; one idea per sentence; no filler ("leverage", "novel", "robust", "seamless", "cutting-edge").
D5. Numbers: at most 3 significant figures on slides; units always (°C, days, cases per week); thousands with a comma (38,546).

## E. No repetition
E1. Each fact, number, figure and equation appears in one place only: one slide in the talk, one section in the document. Later slides may point back ("the temperature model from before"), but do not show it again.
E2. A content map (`notes/proposal/content_map.md`) lists every item and the one slide and section where it lives; a new item is added there before it goes on a slide.
E3. Sections do different jobs and must not overlap: Introduction = the world (dengue, Dhaka, climate); Problem statement = the gap and our idea; Objectives = what we will deliver (no reasons); Justification = why it matters (no methods); Problem background = what is known and what we did so far (methods and preliminary results); Research fields = which fields the work belongs to; Software methodology = the tools and workflow; Feasibility = whether it can be done (data, computing, time).
E4. The Abstract is the only place where everything is summarised once.
E5. The verifier checks for repeated content (same number, figure or sentence on two slides) as part of every review.

## F. Slides: layout and style
F1. Colours (SDSU): red #A6192E (accent only: the one thing to look at, the current section), black #2D2926 (text), gray #8A8D8F (secondary text, axes), white background. Plots: one colour per meaning, the same on every slide (temperature, mosquitoes, dengue, data = black).
F2. Fonts: Source Serif for titles, Source Sans for text (assumed, Anusha did not choose), embedded so they work offline; sizes fixed: title 40 pt, body at least 20 pt, figure labels at least 16 pt, source line 12 pt. No other sizes.
F3. Every slide has the same frame: section heading top left in the same place, slide number bottom right; nothing else in the frame (no logo strip, no footer bar, no decorative lines).
F4. One idea per slide; at most 3 short lines of text, or one figure with a one-line takeaway as the slide title.
F5. No bullet walls, no icons in circles, no gradients, no stock images, no shadows, no clip art.
F6. Figures: our own plots, redrawn in the slide style (same fonts, colours, axis labels with units); every plot has labelled x and y axes.
F7. Equations: typeset (KaTeX); built term by term on click; each term gets a plain-word label.
F8. Notes on slides only when required (project rule H2 in DECISIONS): no captions, footers or remarks that are not needed.

## G. Interactive parts
G1. Each interactive part answers one question and uses only saved, checked values from the repository (no new results are created in the talk).
G2. Every interactive part also has a static state for the PDF copy.
G3. Works offline, from one HTML file; arrow keys move slides; a presenter view shows the speaking notes.

## H. Timing
H1. The talk is planned for 50 minutes (about 1.5–2 minutes per slide, so about 26–32 slides), leaving 10 minutes for questions. Each slide has a planned time in the speaking notes; a rehearsal checks the total.

## I. Speaking notes
I1. Plain, point-wise notes for each slide; for each plot, say what the x and y axes are.
I2. Notes say the source of each number.

## K. Story and motion
K1. The talk is told as one story in four acts, inside the template order: (1) the city and the problem (Introduction, Problem statement); (2) the idea and what we will deliver (Problem statement, Objectives, Justification); (3) what is known and what I built so far (Problem background, Research fields, Software methodology); (4) how it will be done (Feasibility, Time budget, Development stages, Gantt Chart). The last slide before References returns to the pipeline of slide 7, now with the plan on it.
K2. One visual thread runs through the whole talk: the pipeline temperature → mosquitoes → MINN → (dengue). It appears in full once (slide 7) and then only as a thin progress line at the bottom of each slide, the current part in red.
K3. Motion only explains: a data line draws from left to right in time order; an equation builds term by term; a band widens to show randomness; elements appear in reading order. Nothing moves for decoration.
K4. Motion is calm: fades and short slides (at most 8 px), ease-out, 300–600 ms; a data line draws in about 1.5 s. No bounce, spin, zoom, flip, flash, typewriter text or sound.
K5. Each slide has at most one moving moment; the speaker controls each step with a click or the arrow keys, nothing starts on its own except the entrance of the slide.
K6. Motion is turned off for viewers who ask for reduced motion, and the PDF copy shows the final state of every slide.

## J. Files
J1. Presentation: `presentations/2026-12-17-proposal/` (HTML + PDF copy); document: same folder (PDF).
J2. Older versions go to `archive/`; nothing is deleted.

## Exceptions (DECISIONS P31)
Slide 3 (the Dhaka opening) only: dark background (F1), the date acts as the title (F4), the timeline draws with the clock, about 55 s (K4). The title slide has no section heading (F3) and has an SDSU-red panel (left third) with the SDSU seal and the course and date, and a small SDSU wordmark in the lower right corner (supporting marks only). Colour pairs across the deck: dengue = #A6192E on white, #F06E7D on dark; temperature = #2D2926 on white, #C9CFD4 on dark; map dots on dark #FFB3BD with a dark ring; current-section mark on dark #E0475C.

K2 removed (DECISIONS P31): no progress line on the slides.
