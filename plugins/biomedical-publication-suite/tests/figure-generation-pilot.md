# Figure generation pilot

## What the examples test

Four synthetic studies produce five figures. All five were rendered in R and inspected as PDF proofs at approximately 178 mm or 89 mm, including grayscale. The R scripts and mock data are in the [runnable examples](../skills/biomedical-publication-suite/references/figure-house-style.md#runnable-designs). Local checks used macOS, ggplot2 4.0.3, ragg 1.5.2, Cairo, Arial and Poppler. These examples are starting points, not venue templates.

**Recovery trial.** A wide layout shares a week axis across the study schedule, numbers assessed, group estimates and direct contrasts. Fresh readers recovered the 36 m primary difference and the uncertain later difference. Shrinking the whole page to one column made the labels and counts too small. One grayscale reader also noticed a square identified both the home group and the primary contrast. We kept the group symbols in the key, used diamonds for contrasts, labeled the last estimate directly and rebuilt the small version around the contrast alone.

New readers recovered 36 m (95% CI, 15 to 57) at week 12 and 10 m (95% CI, −13 to 33) at week 24 from the wide figure. They could read the primary comparison from the compact proof too. The week 18 lower limit is close to zero. The source table gives the exact interval of 1 to 43 m. The final wide proof adds a cue that the arm markers are offset within visits.

**Linked assay and follow-up panels.** A shared row order links 14 people with four assay columns and six recurrences. Fresh readers recommended larger symbols for unassayed cells and exact times beside the endpoint markers. After revision, new readers in color and grayscale correctly recovered the marker profiles, status and times for P02, P12, P14 and P10. P12, for instance, had M1 unassayed and M3 positive, with censoring at 11 months. Individual patterns in these invented records cannot validate a prognostic marker.

**Existing examples.** Named channels now fix the sign of telephone minus portal. The referral figure keeps its starting group sizes and complete follow-up convention. The forest source previously supplied rounded intervals without a method. The script now fits an unadjusted logistic model per row and calculates Wald limits on the log-odds scale. All displayed odds ratios stayed the same. The interval for patients younger than 65 changed from 0.86–1.63 to 0.85–1.63, women from 0.91–1.71 to 0.91–1.70 and patients with diabetes from 1.06–2.23 to 1.07–2.22. The previous method remains unknown.

## A separate design task

Two fresh Codex agents independently generated an 89 mm plot, R code and a legend from identical synthetic information. One used v1.12.0 and one used a development copy of v1.13.0. Neither had external access or the other agent's work. The question was how large a symptom difference was at the primary visit and what remained plausible at the last visit. Higher scores were worse.

| Week | Mean A | Mean B | Model difference A minus B (pointwise 95% CI) |
|---|---:|---:|---|
| 1 | 23 | 24 | −1 (−3 to 1) |
| 4 | 19 | 22 | −3 (−6 to 0) |
| 8, primary | 14 | 19 | −5 (−8 to −2) |
| 16 | 12 | 14 | −2 (−6 to 2) |

Both built an aligned table and forest plot with the correct direction and intervals. Two independent reviewers saw anonymized proofs in opposite orders, one in color and one in grayscale. Both recovered the primary and last results. The grayscale reviewer preferred the candidate's plain-language direction cue. The color reviewer slightly preferred the baseline's distinctive primary marker and clear space beyond the interval endpoints. We incorporated both observations in the guidance. One task with split preferences is insufficient to infer overall superiority. Color and order also differed between reviewers.

## Repeatable checks

- The [asset tests](test_figure_assets.py) check the synthetic numbers and preview widths. With R dependencies installed, they rebuild all examples in a temporary folder and compare renders before and after reversing the input rows. The comparison is within a single run to avoid platform-specific reference images.
- [Proof tests](test_figure_proof.py) exercise the local print helper. All fonts reported for the five shipped PDFs were embedded in the local check. The proof still needs visual inspection.
- The [gallery tests](test_figure_precedents.py) use invented offline records. A live check on 2026-12-23 found that the clinical topic exposed 50 of 273 indexed figures. A local DOI filter retrieved four entries from one paper. We examined the original first two figures and captions. The survival sample contained all 17 entries for that topic. These counts can change. The search helper only identifies candidates.
- See [behavioral cases](behavioral-evals.json) for further prompts about incomplete gallery access, unlinked specimens, differing estimates, narrow edits and empirical image provenance. Those prompts are manual checks. They are separate from the runs described here.
