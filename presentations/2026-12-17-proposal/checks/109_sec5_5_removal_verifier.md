# 109 Verifier: removal of Section 5.5 (Planned methods for steps 2 to 4)

Files checked: document/proposal.md, document/proposal.pdf, document/COMP797_Proposal_Karve.pdf (byte-identical to proposal.pdf, 20 pages), document/proposal.docx (text only).

## MUST-FIX

None. Equations are numbered (1)–(6) in order with no gaps, and every Eq. reference is valid. The references and citations match, and the TOC and the lists of figures and tables are correct.

## Leftovers from the removed content (report only, for the Sections 6–7 review against the slides)

1. proposal.md l.298 / PDF p.12, Section 7.1: "training the networks and simulating several hundred paths of the coupled model". This is the count of coupled-model paths from removed 5.5. "the networks" (plural) also refers back to the removed MINN training plan.
2. proposal.md l.304 / PDF p.13, Section 7.2, second limitation: "the carrying capacity is not estimated for Dhaka, so mosquito numbers will be interpreted in relative rather than absolute terms". Carrying capacity is no longer introduced anywhere in the text. The same sentence is also in proposal.docx.
3. proposal.md l.302, Section 7.2: "The model comparisons of step 4 do not need such data". The step 4 comparisons are still described in Section 2.4, so this is fine. Listed only for the slide check.
4. proposal.md l.304, Section 7.2, first limitation: "the seasonal drift in Eq. (3) is singular ... bounded in the simulations". This refers to Section 5.4, so it is valid. It is not from 5.5.
5. proposal.md l.165 / PDF p.6, Section 5.2: "moment matching, as in SPINODE (O'Leary et al., 2022)". This is a one-line mention only. No SPINODE details remain beyond 5.2 (and the 1.5/2.4 mentions of O'Leary).
6. Section 2.4 (l.74–88) still describes the planned comparison (stochastic vs. smooth-curve model, switching randomness sources on and off, the MINN trained first on the temperature model and then on the mosquito model). This is the proposed solution, not the 5.5 detail. Check it against the slides.
7. Section 6, Table 4, Step 2 tools: "PyTorch, SciPy". SciPy was presumably for the exact-moment or training details in 5.5. Check that it is still justified by the slides.

The text has no other leftovers: no "Section 5.5" or "5.5.x" cross-references, no Eq. (7)–(10), no k = 0.5, no C = 10,000, no "200 paths of the coupled model", no t-test, no regression of the network error, no Gillespie. ("regression" appears only for parameter estimation in 5.4.2, which is valid.) Section 1.5 roadmap and Section 7.3 stage 2 read as stated.

## Checks

- Equations: \tag{1}–\tag{6}. PDF labels (1)–(6). References in the text are to Eq. (3) only (5.4.2, 5.4.3, 7.2), and all are valid.
- References: 17 entries. Every entry is cited, and every citation has an entry. Gillespie is absent.
- TOC: 5.4 p.8, 5.5 Research fields p.11 (renumbered from 5.6), 6 p.11, 7 p.12, 7.1–7.5 p.12/13/13/13/15. These match the page headings. Specific objective 1 cites "Section 5.4", which is valid.
- List of Figures: 1–4. List of Tables: 1–6. Numbers are in sequence, and the captions match the text.
- Layout, PDF pp.14–16 (printed 10–12): no blank gaps or overflow. Table 3 → 5.5 → Section 6 opening sentence on p.11, and Table 4 floats to the top of p.12 (acceptable).

## MINOR

- Items 1 and 2 above (Section 7.1 "several hundred paths of the coupled model"/"the networks"; Section 7.2 carrying capacity) are the only real orphans of the removed content. Decide on them in the Sections 6–7 review.
