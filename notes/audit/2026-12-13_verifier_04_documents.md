# Audit 04: written outputs and bookkeeping

Auditor: independent verifier. Nothing in the repo was edited. Date: 2026-12-13.
Scope: the paper (v18 + `paper/sections/`), the lab talk (HTML + PPTX), the S3 abstract (md + PDF), the notes, research_steps, and the bookkeeping files (README, START_HERE, FILE_INDEX, PROGRESS, DECISIONS, docs/06–08, references/README).
Method: read the files; grep; pdftotext; a trial compile of the paper in `/tmp/audit/texbuild` (a copy); text outputs pulled out of the notebook JSON. No notebooks were run.

## Problems found

### A. Paper (`paper/latest/Research_under_professor_vaidya_18.tex` / `.pdf`)

1. **CRITICAL: The headline band-coverage numbers, and several other result numbers, cannot be traced to any saved notebook output.**
   - **Where:**
     - Abstract (l.126) and Table `tab:band_coverage` (l.1889–1891): 93.0 / 88.8 / 84.1 %.
     - l.1910: data band 5.09 °C, model band 9.37 °C, 92.8 %.
     - Table `tab:temperature_fit` (l.1850–1851): R² 0.649; "single stochastic realization" 3.309 / 0.312.
     - Table `tab:diurnal_comparison` (l.1783–1786): simulated SD 1.10, 5th percentile 1.85 / 2.16, 95th percentile 5.73.
   - **Evidence:**
     - `notebooks/01_temperature/Temperature_code_with_new_method.ipynb` has 20 cells. None of them runs the 200-run ensemble, the band coverage, the 31-day data band, R², or the diurnal percentiles.
     - Its printed outputs contain only: the parameters, RMSE 3.345 / 2.364, mean diurnal amplitude 3.86 / 3.94, and the summary table 27.11/27.46, 31.28/31.40, 23.56/23.49, 3.99/4.12.
     - A grep of every `.ipynb`, `.py`, `.csv` and `.txt` file finds 92.97, 88.78, 84.12, 5.089, 9.372, 92.78 and 0.649 only in `docs/02` and the S3 drafts. 3.309, 2.16, 5.73 and 1.10 are found nowhere.
     - `notebooks/README.md` says the main notebook does "200-run bands, data band". It does not.
     - The 93 % figure is the only result in the S3 abstract, so that abstract rests on it too.
   - **Fix:** add a saved notebook cell (or a small notebook) that computes the ensemble bands, coverage, data band, R² and diurnal statistics with a fixed seed. Save a CSV in `figures/temperature/`. Re-check every number in the paper against it.

2. **CRITICAL: The paper uses "single stochastic realization" for two different RMSE values (3.345 and 3.309) and does not say which is which.**
   - **Where:** l.1735 gives 3.345 °C for "a single stochastic realization of the seasonal equation". Table `tab:temperature_fit` (l.1851) gives "Single stochastic realization" 3.309 °C, R² 0.312.
   - **Evidence:** only 3.345 is in the notebook output (cell 11, "stochastic solution vs data", which is T_m + A only). 3.309 has no source.
   - **Fix:** say which quantity each number measures (seasonal-only vs complete-model daily mean, and which seed), or use one number backed by an output.

3. **MAJOR: The dB equation in the paper is not the equation that was fitted or simulated.**
   - **Where:** Eq. `eq:B_sde` / `eq:final_B` (l.420–443, 486–508) has additive noise σ_d dW_d. Eq. `eq:temperature_variance` (l.513–519) gives Var[dT] = (σ_m² + σ_d²) dt.
   - **What is wrong:** σ_d is estimated from the amplitude series ε_d (Eq. `eq:rd_sigmad_est`). B is simulated as ε_d sin θ_d with the noise on ε_d (Eq. `eq:epsd_EM`; decision A10). So the noise actually in B is σ_d sin θ_d dW, not σ_d dW, and the Var[dT] formula does not hold for the simulated model.
   - **Evidence:** l.1603 says the amplitude form "has the same drift" and that "the noise enters through the diurnal amplitude". The paper itself admits the noise term is different, but the model equations and the variance formula were not changed. docs/01 Eq. 5 has the same mismatch.
   - **Fix:** either write the dB noise as σ_d sin θ_d dW_d (and correct the variance to σ_m² + σ_d² sin² θ_d), or state clearly that the dB equation is the drift form and that the model is defined through dε_d. Ask the professor, because the boxed equations (A2) are his.

4. **MAJOR: The paper says the model's spread matches Dhaka's, but its own numbers show the model band is much wider than the data band.**
   - **Where:** l.1896 ("magnitude of the stochastic variability in the model is consistent with the variability of observed temperature") against l.1910 (model 95 % band 9.37 °C wide vs data band 5.09 °C).
   - **What is wrong:** the model band is about 1.8× wider than the data's own band. Coverage is still below nominal in all three bands (93.0 < 95, 88.8 < 90, 84.1 < 85).
   - **A further concern (I am not certain how big it is):** the widening around April and October comes from the ω_m A cos θ_m / sin θ_m drift and the arbitrary clip of |sin θ_m| at 0.1 (l.1571). So the coverage figures may depend on that numerical choice. `fig_bands.png` shows sharp bulges at exactly those times.
   - **Fix:** soften the claim. Report the clip as a modelling or numerical choice, and add a sensitivity check (clip 0.05 / 0.2) before quoting the coverage as validation.

5. **MAJOR: The paper does not compile from the repo, and its Results figures are still placeholders.**
   - **Where:** l.950 `\includegraphics{environmental_temperature_model.png}`, and l.1737–1922 (six `\fbox` placeholders, each with "Caption to be added.").
   - **Evidence:**
     - The trial compile gives `! Package pdftex.def Error: File 'environmental_temperature_model.png' not found`. The file is nowhere in the repo. The committed PDF (dated 26 Oct 2026) still contains it.
     - The six placeholder figures are never referenced in the text (labels `fig:seasonal_component` … `fig:data_band` are unused).
     - PROGRESS row 4 says "results 7.1 filled".
     - The matching figures already exist in `figures/temperature/`.
   - **Fix:** add the model-structure PNG to `paper/latest/`, insert the six figures with captions and in-text references, and rebuild the PDF from the `.tex`.

6. **MAJOR: The paper title overclaims and differs from every agreed title.**
   - **Where:** l.90–92: "Data-driven stochastic mosquito dynamics model for predictive dengue risk: insights from dengue outbreaks in Bangladesh".
   - **What is wrong:**
     - The paper contains no dengue outbreak data or analysis (B1 removed it; G2: dengue stays out of the equations).
     - The title differs from the official title (E16), from the Paper 1 working title in the two-paper plan (P1), and from the S3 title (S1).
     - B4 says the title is pending.
   - **Fix:** use a neutral working title (for example the P1 Paper 1 title) and mark it as pending.

7. **MAJOR: The bibliography has only two entries, and some claims have no citation.**
   - **Where:** l.142, l.1389, the Data section, and the references (l.1951–1966).
   - **What is wrong:**
     - Uncited claims: "many deterministic mosquito models …" (l.142) and "typical mid-afternoon temperature maxima" (l.1389).
     - No source is given for the Dhaka weather data (Data section).
     - The references list holds only Allen 2017 and Vaidya–Wang 2021.
     - The two-paper plan lists Liu-Helmersson 2014, Paaijmans 2010, Lambrechts 2011 and Sharmin 2015 as introduction citations. None are cited, and none are in `references/`.
   - Both existing references are real and match the PDFs in `references/` (titles, journal, DOI 10.3934/dcdsb.2021048; Allen IDM 2:128–142). All `\cite` and `\ref` resolve: no undefined keys or labels.
   - **Fix:** cite the data provider and the background literature (first verify each paper exists). Add the volume and pages for Vaidya–Wang.

8. **MINOR: The mosquito simulation section leaves out details that the code and decisions use.**
   - **Where:** Section 6, "Simulation of mosquito dynamics" (l.1623–1671).
   - **What is missing:** the time step (hourly, D4), the warm-up year 2021, the starting values (A = M = C/2), the value of C (10,000; G7), and clipping at zero (D5).
   - N_M is never defined as N_M = M_s (D2): it is called the "total adult female population" (l.782) and then used in λ1.
   - **Fix:** add these details.

9. **MINOR: Some notation is reused or unexplained.**
   - The letter C means both the carrying capacity (l.778) and the covariance matrix C(X) (l.1251).
   - Table `tab:parameter_values` uses b_δ where Vaidya–Wang Table 2.1 uses δ_h. The values match; the rename is not explained.
   - The table label `tab:events` is never referenced.

10. **MINOR: `paper/sections/` is stale and one file is misnamed.**
    - `sec5_stochastic_mosquito.tex` actually contains "Data-Driven Temperature Calibration Framework", not the stochastic mosquito model.
    - `sec3_temperature_model.tex` still uses `\boxed{}`, against B2.
    - `overleaf_draft_attachment.tex` has the old section order.
    - **Fix:** rename the file, or move the old files to `paper/archive/`.

11. **MINOR: The abstract and the drift description are a little loose.**
    - The abstract (l.126) says the model "reproduces the observed mean …". The model mean is 27.46 vs 27.11 °C, and the diurnal SD is 1.10 vs 1.28.
    - l.405 describes the first and second drift terms as two separate mechanisms, but together they are the mean-reversion term.

### B. Lab talk (HTML `presentations/2026-12-dimo-lab-talk/index.html`, PPTX) and S3 abstract

12. **MAJOR: Lab talk slides 4 and 5 present ideas the 10 Dec meeting changed (G3, G4) as finished work.**
    - **Where:**
      - Slide 4 (HTML and PPTX): "Done: built and trained for temperature"; "Output: the predicted temperature 1 and 7 days ahead"; the 7 Dec residual loss shown as the method.
      - Slide 5: "MINN … predicts temperature and follows our equation".
    - **What is wrong:**
      - G3: the professor partly withdrew the 7 Dec residual loss for stochastic equations. The residual MINN learns only the average path (docs/10).
      - G4: first "solve", not 1/7-day forecasting.
    - The deck was built 7–8 Dec, before G3 and G4. If the talk has not been given yet, it now contradicts the professor's latest direction. The repo does not record a talk date or whether it happened.
    - **Fix:** record whether the talk happened. If not, update slide 4 to "first version; next: learn the spread (moment matching)" and drop the forecasting wording.

13. **MINOR: The lab-talk README and the PPTX are out of step with the HTML deck.**
    - The README says the PPTX has the "same wording". It differs: the HTML says "size", the PPTX says "amplitude"; slide 3 step 1 differs ("each day's average" vs "average, highest and lowest").
    - The README says "Checked: the live mosquito simulation gives exactly 35,258". The current deck has no mosquito simulation (that was the archived v3).
    - The README's test list names 2 of the 8 test scripts.
    - E14 is otherwise respected: no mosquito model and no mosquito or MINN score numbers on any slide, and the PPTX speaker notes are empty.

14. **MINOR: The PPTX slide 5 says "All its numbers come from 3 years of real temperatures".**
    - φ_d is assumed (A6), and slide 3 itself says so.
    - **Fix:** "all but one".

15. **MINOR: The repo does not record whether the S3 abstract was submitted, and one PROGRESS entry about it is stale.**
    - PROGRESS l.100 still says "v2 after review". The final is v6 (l.101).
    - The md and the PDF wording match exactly: 318 words, about 1,826 characters, within the 350-word / 2,100-character limit. S1 is respected (no mosquito results; only the 93 % figure).
    - But that 93 % has no saved computation (see item 1).

### C. Bookkeeping

16. **MAJOR: The proposal date is contradictory.**
    - DECISIONS P2 and PROGRESS "Working backwards": proposal "written last (15–16 Dec), presented 17 Dec 2026"; "Professor approves … before 17 Dec".
    - DECISIONS P4 and `notes/plans/2026-12-13_timeline_finish_before_spring.md`: "16–18 Jan: write the COMP 797 proposal last".
    - P4 says it replaces the Spring timeline but does not say what happens to the 17 Dec presentation.
    - **Fix:** one decision line that states the real proposal writing date and the presentation date.

17. **MAJOR: START_HERE.md, the file meant for resuming a chat, is badly out of date.**
    - "Where we are right now (as of 2026-12-07)".
    - The method is called "MMNN prediction" everywhere, including the prompt to paste (F1 says MINN).
    - "Reference papers … the 3 reference papers" (there are now 10).
    - The repo map says notebooks 01→04 and docs 01→08 (now 01–08 and 01–12).
    - No mention of `research_steps/`, `notes/plans/`, `notes/s3/`, or G1–G9, P1–P5, S1, H1–H3.
    - Open questions list C and "real mosquito counts", which were answered on 10 Dec (G7, G2).
    - Next step 2 says "Add the MMNN method … into the paper (Sections 6 and 7)". That contradicts P1 (Paper 1 has no MINN) and G4.
    - **Fix:** rewrite section 3, the map and the prompt.

18. **MAJOR: The name rename (F1) was never carried out, so MMNN and MINN are mixed across the repo.**
    - F1 (7 Dec) decided MMNN → MINN. The rename still has not been done.
    - MMNN remains in (count per file): README 5, START_HERE 6, CLAUDE.md 1, PROGRESS 10, FILE_INDEX 9, docs/03 11, docs/05 10, docs/06 2, docs/07 5, docs/08 2, notebooks/README 3, src/mmnn_mosquito.py 19, presentations/latex 59, figures folders `mmnn_*`, notebooks 02 and 04.
    - README "Naming rule: called MMNN prediction everywhere" and CLAUDE.md "the method is 'MMNN prediction'" contradict F1.
    - The CLAUDE.md check "search for the old method name" is now ambiguous: the old method name, or MMNN?
    - **Fix:** do the F1 rename, or write a decision that MMNN is kept for the end-value network and MINN is used for the new ones. Update the rule lines either way.

19. **MAJOR: FILE_INDEX.md is stale.**
    - Listed but missing: `presentations/2026-12-dimo-lab-talk/mosq_mmnn_7day.png`, `reg_vs_data.png`, `reg_vs_equations.png` (moved to `archive/v1_12_slides/`).
    - 58 files exist but are not listed. Among them:
      - docs/10–12; notebooks 06–08; `figures/minn_moments`, `figures/noise_split`, `figures/paper1_experiments`;
      - all of `notes/meetings`, `notes/plans`, `notes/s3`, `notes/official`, `notes/proposal`, `notes/professor`;
      - `research_steps/`; 7 new references; the PPTX; the S3 PDF; `tools/make_s3_abstract_pdf.py`.
    - The sizes are stale (DECISIONS listed as 9 KB; it is 27.7 KB).
    - **Fix:** regenerate the index.

20. **MAJOR: PROGRESS.md contradicts itself and is stale.**
    - "Last updated: 2026-12-11", but it has entries up to 12-13.
    - The "Done" table stops at item 15. The noise split, docs/10, MINN mean+spread and Paper 1 experiments appear only in the log.
    - In the "Project end goal and plan", steps 2, 3 and 5 are done (docs/11, docs/04 noise split, docs/12) but not ticked.
    - "Next steps after 10 Dec" items 1 and 3 are done (docs/10, docs/11).
    - The "Older list" says the talk is a "5-chapter scroll story". That was superseded by the slide deck (E8, E14).
    - The "Older list" item 2 says to add the MMNN method and results to the paper. That contradicts P1.
    - Open questions 1 (C) and 3 (mosquito data) were answered by G7 and G2.
    - Log 2026-12-11 points to `notes/plans/2026-12-11_full_project_timeline.md`. That file now exists only as `notes/plans/archive/2026-12-11_full_project_timeline_v1_spring.md`.

21. **MAJOR: docs/08_how_to_run.md and the folder READMEs are incomplete.**
    - docs/08 covers notebooks 1–4 only; 05–08 are missing.
    - It says "Each asks you to upload the xlsx". Notebooks 06 and 08 do not read the xlsx at all.
    - `notebooks/README.md` is missing 06–08 and wrongly claims notebook 01 does the bands and data band (see item 1).
    - `figures/README.md` is missing `minn_moments`, `noise_split`, `paper1_experiments`.
    - `presentations/README.md` says "index.html + 3 images" (the images are archived) and does not list the PPTX or the `2026-12-s3-abstract/` folder.
    - `notes/README.md` describes `meetings/` as holding "transcripts" (contradicts H1). It does not list `plans/`, `s3/`, `official/`, `proposal/`, `professor/`.
    - The paths and names that *are* in docs/08 are correct: the notebooks exist, and `src/mmnn_mosquito.py` has `DATA_PATH` at line 5.

22. **MINOR: README.md is stale.**
    - The docs list stops at 09; 10–12 are missing.
    - The layout says "docs/ (01–08)", "references/ Vaidya & Wang, Allen, Han–Jentzen–E", and notebooks 01–04.
    - `research_steps/` is not mentioned.

23. **MINOR: DECISIONS.md is in the wrong order and has stale "ask" items.**
    - Section F comes before E; E5 is at the end of E; H2 and H3 come before H1.
    - D3 "Ask Prof" (C) and B4 / B6 are not marked as answered (G7) or still open.
    - E9–E13 (the deck with mosquito numbers) are not marked as superseded by E14.
    - The working copy has uncommitted changes (H3 in DECISIONS.md and the "Three roles" section in CLAUDE.md, per `git status`).

24. **MINOR: docs/07_project_timeline.md has items out of order and one inaccurate line.**
    - Phase 7 runs …35, 38, 39 … 48, 37, 36, 49.
    - Phase 2 says "index/TOC added", but v18 has no `\tableofcontents`.

25. **MINOR: docs/06_glossary_simple.md has no entries for the newer terms, and its MMNN line conflicts with F1.**
    - Missing: MINN, residual loss, moment equations, moment matching, Wiener process per event, noise split.
    - It still defines "MMNN prediction" as the current name.

26. **MINOR: The same "both random" case reports two different values without explanation.**
    - docs/04 and E12: both random gives 32,738 (−7.15 %).
    - docs/04 noise split, case 4 (also both random, C = 10,000, 200 runs): 32,762 (−7.08 %).
    - This is almost certainly a different seed, but no doc says so.
    - **Fix:** state the seeds.

27. **MINOR: references/README.md entries are incomplete.**
    - Authors are missing for "A comparative investigation of neural networks…": the PDF names Enze Shi and Chuanju Xu.
    - Authors are missing for the npj 2025 loss-formulations paper: Vaisband et al.
    - All 10 PDFs open and match their README titles. The Vaisband PDF (153 MB) is local and gitignored, as the README says.

### D. Rules

28. **MAJOR (H1): A meeting transcript is still in the repo and on GitHub, and older transcripts remain in the git history.**
    - `notes/meetings/2026-12-07_meeting_transcript.txt` (4.6 KB, Whisper text) is tracked in git and pushed.
    - `notes/meetings/2026-12-07_professor_meeting_MINN.md` links to it ("Full transcript … `2026-12-07_meeting_transcript.txt`").
    - The 10 Dec transcripts were deleted in b469aec, but they are still in the history (added in 42333b0: `2026-12-10_meeting_transcript.txt`, `…_timestamped.txt`, 349 lines).
    - **Fix:** remove the 7 Dec transcript and the link. If Anusha wants the rule to cover history too, the history would need rewriting. That is her decision.

29. **MAJOR ("the old method name" only in rule lines and `archive/` folders): the old method name text sits in files outside `archive/` folders.**
    - Offending files:
      - `presentations/latex/archive_handout_v1.tex` (many hits) and `presentations/latex/archive_summary_paper_style.tex` (about 30 hits). "archive" is in the file name, but the files are not in an `archive/` folder.
      - `presentations/2026-11-handout/v2_handout_before_MMNN_rename.pdf` (9 hits) and `v1_paper_style_summary_REJECTED.pdf` (20 hits).
      - `notes/chat_excerpts/c80dcd66.txt` (an instruction line; arguably a rule line).
    - Not problems:
      - The grep hits in notebooks 01 to 04 are false positives inside base64 PNG data.
      - docs/03 and docs/06 hits are rule lines.
      - No the old method name in the current paper, the decks, the PPTX, the zip, the S3 PDF, or the current handout and speaking-notes PDFs.
    - **Fix:** move these four files into `presentations/latex/archive/` and `presentations/2026-11-handout/archive/`.

30. **MINOR ("predicted", never "guessed"):** `docs/10_what_our_networks_do.md` l.26: "The network makes its own guess along the same path." `notes/chat_excerpts/401ae73b.txt` contains "Guessed" (a raw excerpt). Nothing else outside `archive/`.

31. **MINOR (H2): the paper carries draft-only text.** It has "Caption to be added." placeholders and `% To be added` stubs (see item 5). These are fine in a working draft, but they must not reach any version sent out. No unrequested headers, footers or notes were found in the S3 PDF (title, author, mentor, "Abstract" only), the PPTX (empty notes), or the HTML deck.

### E. Large / sensitive files

32. **MINOR: The repo is heavy, and I did not check the screenshots for personal data.**
    - No credentials, API keys, tokens, e-mails or student IDs found by grep. No git object over 20 MB. The 153 MB Vaisband PDF is correctly gitignored.
    - Heavy items:
      - The notebooks carry base64 figures (01_temperature is 3.9 MB).
      - `presentations/2026-11-handout/` holds 11 MB of near-duplicate PDFs plus a 2.8 MB zip that copies `figures/`.
      - `notes/screenshots/` holds 27 images (7 MB). I did not open them one by one, so I cannot confirm they hold no personal data.
    - `notes/official/…title_form.png` is cropped to the title line only.
    - **Fix:** look through the screenshots once.

## Checked and correct

- Paper Table `tab:temperature_parameters`, the yearly amplitudes 4.3132 / 4.2577 / 5.0552, 1026/69 days, the T_det formula, and the 22.6–31.7 °C range all match notebook 01 outputs and docs/02.
- Table `tab:temperature_summary` (27.11/27.46, 31.28/31.40, 23.56/23.49, 3.86/3.94, 3.99/4.12) and RMSE 2.364 / 3.345 match notebook 01 cell 11 and cell 18. Observed ε_d SD 1.28 and median 3.88 match cell 2.
- The mosquito parameter table matches Vaidya–Wang Table 2.1 value by value (checked in the PDF) and docs/04.
- The temperature SDEs (sin/cos form, A2), the integrating factor and the analytical solution are correct and match docs/01. φ_d = 0.625 gives a 15:00 peak. The Allen 2017 citation for mean-reverting environmental noise is supported (Allen 2017 §8).
- The event table, jump vectors, diffusion matrix and covariance GGᵀ are correct and match docs/04. One Wiener process per event (G6).
- The section order matches B5. No dengue term (B1, G2). No MINN in the paper (P1). No undefined `\ref` or `\cite`.
- The S3 abstract md equals the PDF text, is within limits, and follows S1. 321,179 (DGHS 2023) is consistent across the abstract, deck and DECISIONS E7.
- Lab talk HTML and PPTX: temperature-only (E14). The numbers 27.11, 4.54, 268.4, 0.111, 1.037, 3.86, 0.278, 0.884 and 1,096 match docs/02. Official title on slide 1 (E16). No mosquito or MINN score numbers.
- research_steps 01–04 and docs/11–12 numbers match `figures/noise_split`, `figures/minn_moments` and `figures/paper1_experiments` CSVs: −0.65 / −7.15 / −22.76 %; σ_d −6.33 to −9.49 %; waves −6.89 to −7.45 %; C −7.14 %; 0.5 h −7.06 %; MINN moments 0.03/0.20, 0.06/0.80, 0.14/0.44, 0.19/1.84; coverage about 94 %.
- docs/07 item 31 (0.08–0.12 %, 0.50–0.64 %) and E24 (2024 RMSE 2.025) match `minn_residual_temperature_results.csv`.
- No `nn` used as a variable in `notebooks/`, `src/` or `tools/` outside `notebooks/archive/` (only `v5_…before_rename.ipynb`).
- The references in `references/` are real publications whose PDFs match their README entries.

## Summary

The temperature equations and the parameter, summary and mosquito-parameter tables in the paper agree with the notebook outputs and with Vaidya–Wang. The newer research_steps and docs numbers match their CSVs. The main problems are:

- **(1, 2) Untraceable numbers.** The paper's validation numbers have no saved computation in the repo: 93.0 / 88.8 / 84.1 % band coverage, the data-band widths, R² 0.649, the 3.309 / 0.312 realization and the simulated diurnal percentiles. The 93 % is also the only result in the S3 abstract. Notebook 01 does not compute any of them, though its README says it does.
- **(3, 4) Model and claims.** The dB equation and the Var[dT] formula do not match how σ_d was estimated and simulated. The paper calls the model's spread consistent with the data while reporting a model band about 1.8× wider than the data band.
- **(5–7) Paper state.** The paper does not compile from the repo (missing PNG), its Results figures are placeholders, its title claims dengue-outbreak insights it does not contain, and it cites only two references.
- **(16–22) Bookkeeping.** It has drifted well behind the work: the proposal date conflicts (17 Dec vs 16–18 Jan); START_HERE is frozen at 7 Dec; the MMNN→MINN rename (F1) was never done; FILE_INDEX misses 58 files and lists 3 that moved; PROGRESS, docs/08 and the folder READMEs omit notebooks 05–08 and the new folders.
- **(28, 29) Rules.** The 7 Dec transcript is still tracked, against H1, and older transcripts remain in git history. Two LaTeX files and two PDFs with "the old method name" sit outside `archive/` folders.
- **(12) Lab talk.** Slide 4 still presents the residual-loss, 1/7-day-forecast MINN as done, which the 10 Dec meeting (G3, G4) revised.
