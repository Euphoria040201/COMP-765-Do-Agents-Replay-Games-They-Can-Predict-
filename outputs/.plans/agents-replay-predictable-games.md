# Plan: agents-replay-predictable-games

Source material: `main.tex`, `results.tex`, `references.bib`, `figures.txt` (6 plates), `followup.txt` (2 plates) at commit aab4f35.
Target: `papers/agents-replay-predictable-games/main.tex` (LaTeX, because the source is LaTeX), plus compiled PDF.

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
