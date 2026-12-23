# Templates

Formats for the audit's records. During the audit everything lives in `_audit/`. After implementation, the changelog entry, the audit's record in `archive/audit_<date>/`, and a short block in the agent instructions remain; the workspace is erased. Keep every record short: the records exist so the user can check your judgment and decide.

## Contents

1. `_audit/register.md`: substantive analyses and material exploratory observations
2. `_audit/REPORT.md`: the narrative, the verdict, and the recommendations
3. `_audit/README.md` status lines
4. `docs/CHANGELOG.md` entry, written after implementation
5. `archive/README.md` entry
6. "Settled decisions" block for the project's agent instructions

`archive/file_moves.csv` has one row per affected file: timestamp, run_id, step, action, src, dst, size_bytes, sha256, reason, status (`done`). `safe_move.py` writes these rows when you use it; when you move files by hand, append the same row for each file yourself.

## 1. `_audit/register.md`

Write entries for substantive new analyses before running or delegating them. Fill in the result afterwards, whatever it shows. A preliminary plot or inspection can run directly. If it changes the interpretation, record the result and how it was found, labeled retrospective. Verification (reruns, recomputed counts and numbers, re-derivation of the headline, fixes) does not go here.

Every decision rule names the result that would weaken or overturn the claim, not only the one that would support it. A sensitivity result shows how much the conclusion depends on a choice. It never makes the alternative the new primary analysis by itself: that choice is made on scientific grounds, and if it changes the primary analysis it is a reframing the user decides.

```markdown
### A1. How does mortality by marker group vary over the first year after enrollment?
The original question concerns the full year. A secondary analysis will describe the first
30 days and the rest of that year among day-30 survivors. The clinical rationale is the intensive
follow-up period ending at day 30. Hold the enrollment groups and adjustment set fixed.

Before fitting, plan to report both intervals regardless of direction. If the later estimate
allows an important excess, leave persistence open. A claim that the association differs
over time needs a direct comparison. Reassess the question if the population or clock changes.

Registered during the audit before running _audit/work/analysis/sandbox/04_periods.R.
High versus low marker at enrollment, hazard ratios with 95% confidence intervals
- Days 1–30, 2.10 (1.50–2.94).
- Days 31–365 among day-30 survivors, 1.08 (0.79–1.48).

Lead with the early association. Keep the full-year estimate and the uncertain later
association. Present the period analysis as exploratory.
```

If an analysis cannot be run as registered, its result is "could not be run as registered", with the reason. Do not substitute a different analysis under the same entry.

End the register with **Considered and set aside**: one line per idea, no elaboration.

## 2. `_audit/REPORT.md`

Aim for something the user can read in ten minutes. The narrative is the centerpiece: every recommendation follows from it. The narrative formats of biomedical-publication-suite (`references/narrative-frameworks.md`) and manuscript-builder (`project_narrative.md`) are the models; use the project's own narrative file format when it has one.

```markdown
# Audit of <Project>, <YYYY-MM-DD>

## The scientific narrative

### As found
The chain the current draft tells, in three to five sentences: what is known -> the unresolved tension ->
why this study addresses it -> the pivotal finding -> what that finding changes.

### Updated
The same chain, as the paper will now tell it. Then:
- Findings, ranked: central (one, two at most), supporting, secondary. One line each, with the estimate.
- Claim boundaries: what the design supports saying, in the verbs it supports.
- Storyline: title, abstract lead sentence, central figure, Discussion opener, section order.

### How and why it changed
| Element | As found | Updated | What changed it |
|---|---|---|---|
| Population | patients at diagnosis | 4,106 patients alive at enrollment | F2. For 132 later entrants, counting time from diagnosis credited survival required to enter the registry. Deaths before enrollment were unavailable. |
| Pivotal finding | high marker associated with higher mortality from diagnosis (HR 1.57) | higher mortality hazard in the first 30 days after enrollment (HR 2.10, 95% CI 1.50–2.94). Among day-30 survivors, the later association remained uncertain (HR 1.08, 95% CI 0.79–1.48) | F1 and F2, then A1. Retain the corrected full-year estimate. |

Promoted, subordinated, or dropped: one line each, with the reason.

## Verdict
Two or three sentences: where the project stands and the single most important thing the audit changed or
found. A fatal flaw is the exception to the order: state it plainly at the very top of the report, above
the narrative, with the proposed salvage.

## Recommendations
A numbered list of decisions. For each: what you recommend, what it changes in the project, what the
user loses by declining, and which other decisions it depends on. Adopting the updated narrative usually
comes first.
1. Adopt the updated narrative (a reframing): yes. Changes the title, abstract, and Discussion opener.
2. Correct the join (F1) and approve the switch to prognosis from enrollment (F2).
3. Include A1 as an exploratory analysis alongside the primary comparison.
4. Reorganize the repository (proposal/reorg_plan.csv): yes.
5. Replace the abstract and changed sections with the drafts in proposal/: yes.
6. Documentation: README, docs/, agent instructions.

## Scientific review
Explain what the investigator wants to learn and what the study actually measures. Distinguish reproduction, implementation accuracy, fit to the question and support for the interpretation. Judge the contribution against the best alternative and explain what further investment could change.

| Decision | What was done | Verdict | Better alternative (if clearly better) | Action | Rationale |
|---|---|---|---|---|---|
| Missing BMI | Complete-case analysis excluded 31% | Investigate selection | Compare with a justified imputation model and examine departures from its assumptions | Check the missingness process by site and year | Mortality was 12% among those missing BMI and 7% among those with recorded BMI. That difference alone establishes neither bias in the adjusted comparison nor the validity of imputation. |

## Accuracy and repairs
Reproduction chain, one line per run:
- Run A, as found: _audit/baseline (212 outputs).
- Run B, original code from raw, in _audit/work: 205 of 212 outputs verified; 7 different (table3.csv is stale).
- Run C, after fixes: differences from B are exactly those in the fixes table.
- Not checked: figure 4 needs the licensed extract, which is not in the project.

| # | Problem | Bin / status | Fix | Effect on results |
|---|---|---|---|---|
| F1 | Join produced 212 extra rows | Fixed in working copy | Restore one marker record per patient at enrollment | 4,318 rows to 4,106 patients. HR 1.57 to 1.52 before correcting time zero |
| F2 | Marker measured at entry, pre-entry survival counted from diagnosis | Proposed change of question | Compare marker groups from enrollment | Full-year HR 1.44 (95% CI 1.16–1.79). This cannot establish prognosis at diagnosis. |

Reported numbers that change: each one, old -> new, with its source cell.

## New analyses
For each: the question, why it earned its place, the result, and its role in the updated narrative.

## Further directions
At most five, ranked by how much each would strengthen or extend the work, one or two sentences each.
Considered and set aside: one line each.

## Repository proposal
Proposed tree beside the current one; old-to-new path map (proposal/reorg_plan.csv, dry run passed);
code and documents that reference moved paths; rollback (reverse moves from the log); verification
commands.

## Written material
Drafts in proposal/ and what they replace. Material outside the project that would need updating
(listed, never edited).

## Open items
Anything under investigation, blocked, or not checked.
```

## 3. `_audit/README.md` status lines

`audit_workspace.py open` writes the README. Update its status line as the audit moves:

- `part 1, audit in progress.`
- `part 1 complete: report written, waiting for the user's decisions.`
- `part 2: implementing decisions 1, 2, 4 (declined: 3, 5).`
- `part 2 complete: verified; ready to close.`

## 4. `docs/CHANGELOG.md` entry (after implementation)

This entry is what survives the workspace, so it carries the honest record: what changed, why, and each analysis's status.

```markdown
## <YYYY-MM-DD>: senior investigator audit
- Adopted prognosis from enrollment. The early mortality association merits attention.
  Its persistence among day-30 survivors is uncertain.
- Removed 212 extra rows from the join (HR 1.57 to 1.52). Comparing high versus low marker
  from enrollment changed the question (4,106 patients, full-year HR 1.44, 95% CI 1.16–1.79).
- A1 was registered during the audit and remains exploratory. Both periods appear in Results.
  See archive/audit_<YYYY-MM-DD>/analysis_register.md for estimates and decisions.
- Reorganized: 19 files moved, 18 archived (archive/file_moves.csv); the audit's record, with prior
  versions of edited files, in archive/audit_<YYYY-MM-DD>/.
- Declined: renaming the manuscript folder.
- Verified: the project's rerun matches the audit's final run (compare_outputs VERIFIED); inventory PASS.
```

## 5. `archive/README.md` entry

One entry per archived batch, newest first (`audit_workspace.py close` adds its own entry for the audit's record):

```markdown
## <YYYY-MM-DD> audit
- `archive/analysis/rescue_models.R`: superseded model script; replaced by
  `analysis/scripts/survival_models.R`, which reproduces its estimates with the corrected join.
- `archive/agent_workspaces/_GPT/`: scratch work from an earlier agent; nothing in the pipeline
  or manuscript depends on it.
```

## 6. "Settled decisions" block

Add to the project's agent instructions (`AGENTS.md` or its equivalent), ten lines at most:

```markdown
## Settled decisions (audit <YYYY-MM-DD>; see docs/CHANGELOG.md)
- Describe the early mortality association and uncertainty about later hazards among survivors.
- Include all registry participants from enrollment, when the marker was measured.
- Not pursued, deliberately: age-stratified headline models; facility-size exposure.
```
