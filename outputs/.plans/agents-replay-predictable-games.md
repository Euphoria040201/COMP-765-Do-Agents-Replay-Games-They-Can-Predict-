# Plan: agents-replay-predictable-games

Source material: `main.tex`, `results.tex`, `references.bib`, `figures.txt` (6 plates), `followup.txt` (2 plates) at commit aab4f35.
Target: root `main.tex` (two-column IEEEtran conference, 8 pages) plus `main.pdf`. An earlier single-column draft under `papers/` was superseded and removed.

## Proposed title
Do Agents Replay Games They Can Predict? Separating Cue Use, Prediction Accuracy, and Replay Choice in a Controlled Flight Game

## Structure
1. Introduction (problem, design in one paragraph, findings, contributions)
2. Related Work (world-model evaluation; learned dynamics; machine play)
3. Paper Glider: Task and Ground Truth (interface conditions; dynamics; outcome regimes; timing audit)
4. Experimental Protocol (launch sets; prediction queries; bar-value interventions; replay sessions; metrics and baselines)
5. Results (E1 primary prediction; E2 value interventions; E3 balanced replication; E4 replay)
6. Case Analysis (trajectories; fresh launches; order sensitivity)
7. Discussion (three separable claims; reporting protocol)
8. Limitations
9. Conclusion
Appendix A closed form, B run accounting, C query and response formats

## Key claims and their evidence home
| Claim | Evidence in source |
|---|---|
| Informative 18/24 vs decorative 16/24 vs original 16/24; 2 wins / 0 losses / 22 ties | main.tex Sec. "Paired successes"; plate 3 grid |
| Both wins are boosted stable-miss queries at one nominal configuration (test-01, test-07) | plate 3; main.tex case studies |
| Truthful repeat 19/24 (23/24 agreement), fixed 18/24, reassigned 9/24; 13-3 and 3-2 paired | results.tex `\ablationResult`, `\followTable` |
| Answers move with displayed bar length (6/6 shorter -> fewer YES; 4/6 longer -> more, 2 unchanged) | main.tex "Do replies move with the bar?"; followup plate 2A |
| Balanced set: informative 17/24 vs decorative 18/24 (3 vs 4 unique wins) | results.tex `\balancedResult` |
| Replay 6 vs 6; A chosen 8/12; 4 of 6 blocks flip with order; all actions were boosts | main.tex replay section; plate 5 |
| Coast / boost thresholds 8.0764 / 6.7322 | main.tex Sec. "A threshold with an exact answer" |

## Verification log
| Check | Method | Result |
|---|---|---|
| Case-study peaks (test-01/04/07/10), 8 values | independent re-implementation of Eqs. (1)-(2), `verification/check_dynamics.py` | all match to 2 d.p. |
| Thresholds 8.0764 / 6.7322 | bisection on the same re-implementation | match to 4 d.p. |
| Closed form (coast, boost@12) | compared against step simulation | identical peaks |
| test-01 boost shortfall 12.79 | 69 - 56.21 | match |
| Every primary-set count in text and Table (totals, sensitive, fully correct, class-wise, per-seed, wins/losses) | recomputed from hand transcription of plate 3, `verification/check_counts.py` | all match |
| Baseline scores 17/24, 15/24, 3/6, 6/6 | same script | match |
| Replay counts (6/6, A 8 / B 4, 4 switching blocks) | read off plate 5 | match |
| Reassignment examples (0.4178->0.739, 0.7379->0.4136, 0.8235->0.5348) | rank rotation by six on pulls read from text/plate 2 | consistent |
| Call accounting 72+48=120, follow-up 72+48=120 | arithmetic | match |
| Follow-up counts (19/18/9, 17/18, 13-3, 3-2, 3-4) | internal arithmetic only | consistent; raw responses NOT in repository, so not independently re-derived |
| Balanced-set peaks (49.08, 69.35, 116.90, 160.23), setup-02 peak 57.88 | none possible | launch parameters not in repository; carried over as reported |
| Engine vs vertical-only agreement 6e-6; pixel-level reconstruction check; token counts | none possible | carried over as reported by the author |

## Added by the rewrite (derived, not new data)
- Exact two-sided sign tests on reported win/loss counts.
- Baseline "fully correct" and class-wise cells, and original-rendering class-wise cells, derived from plate 3.
- Error-structure observation (boost false positives on stable-miss launches), derived from plate 3.

## Citation checks
| Key | Check | Status |
|---|---|---|
| warrier2026worldtest | arXiv 2510.19788 + PMLR v306 record | title, authors, ICML 2026, pages 133215-133246 matched |
| cloos2026play | arXiv 2610.07130 | title, authors matched; description in text corrected to match abstract |
| hafner2023dreamer | arXiv 2301.04104 | title, authors matched |
| planet | arXiv 1811.04551 | title, authors matched; venue (ICML 2019) kept from original bib, not re-verified |
| dreamer | arXiv 1912.01603 | title, authors matched; venue (ICLR 2020) kept from original bib, not re-verified |
| course765 | GitHub notes page | page resolves, covers PlaNet and Dreamer; instructor name kept from original bib |

## Course requirement checklist (COMP 765 Project Requirements, 2 Nov 2026)
| Requirement | Where it is addressed | Status |
|---|---|---|
| Goal or hypothesis; sub-part of the target paper examined most deeply | Sec. I (Starting point, Goal, Hypotheses) | done; target paper assumed to be WorldTest |
| Proposal to improve the method | Sec. V (Proposed changes to intervention queries) | done |
| Related work in own words, incl. class material | Sec. II (PlaNet, Dreamer family, course notes) | done |
| Papers after the target paper | Sec. II (WorldTest ICML 2026 version; Cloos et al. 2026) | partial: only two post-target items; course repo and peers' papers could not be fetched |
| Method recap of the target paper in own words | Sec. III-A | done, from the arXiv HTML (fetched text was truncated at ~100k of 155k chars) |
| Detail beyond the original Method; technical support for hypothesis | Sec. III-D (closed form, regimes, support for H1 and its limit) | done |
| Data and findings | Sec. IV, Tables I-III, Figs. 3-8 | done |
| Conclusion: wrap-up, learned, surprises, changed assumptions, open questions | Sec. VI | done; reflective statements need the author's confirmation |
| 6-8 pages, standard template, two-column preferred | IEEEtran conference, 8 pages | done |

## Revision 3 (2026-12-01): general protocol, plain language, RSI background
- Framing: the contribution is a game-independent protocol (Sec. III-B/C: matched versions with a placebo, paired action questions, blind baselines, cue interventions, replay choice in both orders); Paper Glider is the test game (Sec. III-D).
- RSI explained in Sec. I and Sec. II from verified public sources. The research question is stated as the report's own.
- Related work compares with Dreamer (presented by a classmate in the paper sessions).
- Terminology: success/failure instead of crossing/miss; launch types "fails either way / boost-dependent / succeeds either way"; "pair accuracy" instead of "fully correct"; "placebo" for the decorative panel; "majority rule" and "action-only rule"; experiments numbered 1-4 with descriptive names. Figure plates keep their original labels, mapped in captions.
- New citations checked this session: Schmidhuber 2007 (title via two reference lists), Zhang et al. DGM (arXiv 2505.22954, ICLR 2026), Wang et al. HGM (arXiv 2510.21614, ICLR 2026), Wu et al. RSIGame (arXiv 2609.39045, PDF read), Chen et al. Recursive Game Creator (arXiv 2610.08621, PDF read).
- Not verified, therefore not cited: TD-MPC, Dreamer 4, JEPA papers (mentioned only via the course notes, which list them), position-bias literature.
- Course AI policy (course README): AI text must be cited; an Acknowledgment section states the AI assistance.
