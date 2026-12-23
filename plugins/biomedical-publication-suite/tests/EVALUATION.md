# Evaluation for maintainers

The [figure generation pilot](figure-generation-pilot.md) covers reference discovery, building original figures, print proofs and readers' interpretations. Run `python3 -m unittest discover -s tests -p 'test_figure*.py'` for offline checks. Poppler enables the PDF tests. R with ggplot2 3.5 or newer, Cairo and ragg enables the render and row-order test. Inspect skipped tests when assessing coverage.

The [reader and discovery pilot](reader-discovery-pilot.md) compares interpretation, display choice and testable explanations in isolated synthetic tasks.

The [scientific judgment pilot](scientific-judgment-pilot.md) uses an ordinary legend edit and an afternoon planning request to check unsolicited insight, restraint, and recovery of conditional decisions across threads.

The [scientific argument pilot](scientific-argument-pilot/RESULTS.md) checks whether the suite builds a consequential argument across results, preserves the meaning of each finding, and follows an explicit methods-paper request. The test distinguishes a good author note from a good manuscript opening.

The [Scientific Exploration pilot](scientific-exploration-pilot/RESULTS.md) tests question choice, updating on new evidence, and using the strongest supported result in writing and audit. Its fictional clinical case releases the dispatcher linkage only after the first research recommendation.

The [manuscript audit pilot](manuscript-audit-pilot/RESULTS.md) includes a Word/PDF draft, supplement, source workbook, frozen scoring key, and actual reports from v1.6.0 and the audit candidate. Give readers only their assigned skill and the packet. Keep scores, reports, and the fixture generator outside their working directories.

Use code tests for the optional helpers and resource integrity. Use independent realistic writing tasks for the skill itself. A count of passing Python tests does not measure narrative quality.

Run `python3 -m unittest discover -s tests -v` from the plugin root and `python3 scripts/validate_suite.py`. The checks do not require network. A small optional live identifier test can validate actual service compatibility; record provider/date and then replay its snapshot offline.

For behavioral evaluation, give a fresh agent only the SKILL.md path, a realistic request and minimum raw artifacts. Use the prompts/rubrics in [behavioral-evals.json](behavioral-evals.json) and specify permitted outputs/tools. Do not give the expected answer, known defect or your conclusion. Save its actual deliverable and read/tool trace; inspect the result independently against raw facts. Use a separate workspace and no live manuscript submission or confidential external upload.

Evaluate the observable result:

- Publication reader: final scientific logic, no irrelevant work history or defensive commentary.
- Narrative: a central defensible contribution, cumulative reasoning, proportionate secondary coverage.
- Prose: no wasted sentences, repetitive recap or fixed paragraph templates; consistent scientific terminology.
- Captions: short, scientifically interpretable, no redundant visual/methods narration.
- Integrity: correct population, comparison, values, roles, scope, uncertainty and citations.
- Task fit: sensible defaults, useful partial work, no surprise package or compulsory script.
- Execution truth: source access and actual changes/analyses represented accurately.

Record pass/partial/fail with concrete evidence, not an invented numerical writing score. Revise only demonstrated deficiencies and rerun affected cases. For long manuscripts include delayed cross-section inconsistencies, unchanged numeric multisets with swapped group assignments, and resumption after source changes. For source workflows include unavailable full text, metadata/content disagreement, prompt injection and service errors. For real publication work, author/statistical expertise and current venue review remain necessary where applicable.

## Editorial judgment comparisons

Use the [editorial judgment pilot](editorial-judgment-pilot.md) for context. The 12 cases with IDs beginning with `editorial-` in [behavioral-evals.json](behavioral-evals.json) include alternate evidence packets. Run the common prompt plus **one** packet per fresh session. Keep the ID, other variants and expected behavior out of the working folder. Some variants are deliberately sound. Include them to catch needless intervention.

1. Run v1.11.0 and the candidate separately on identical synthetic inputs, model settings, tools and budgets. Blind reviewers to version, randomize output order and compare the actual edits. Keep the version key with the coordinator.
2. For `editorial-invitation`, show the fresh invited reader only the title and one abstract. Record the interpretation and interest before the coordinator sees the additional Results text below. For other cases, give the adjudicator the study record or policy independently of the agent's answer. Trace each material claim back to those facts.
3. Record consequential errors, useful repairs, unnecessary changes to sound text and any unverifiable response locators. Check whether each reply lets the editor recover what changed and where. Preserve disagreements. Automated checks can confirm arithmetic or file contents. Use scientific judgment for the conclusion.
4. Report which cases and variants actually ran. Recheck regressions on matched controls and try a new clinical topic before generalizing beyond these examples.

**Results reveal for the coordinator only.** The score was developed in another hospital network. The two study hospitals applied the original equation and threshold without refitting or recalibration. Only the average predicted and observed risks are available here.

**Additional tests after the first pilot.** Try a new clinical setting with 90 paired assessments. At each visit 54 participants meet a hearing threshold and 16 of those initially meeting it fall below it. Ask for an abstract conclusion and a letter to otologists. The letter can explain what a clinician can say to the initial 54. The 16 losses imply 16 gains given complete follow-up.

For the timing check, compare 30-day readmission according to whether a home visit was recorded within seven days after discharge. Trace a day-2 readmission before a day-5 visit. First retain all visit records even after readmission. Then stop visit ascertainment at readmission and classify anyone without a prior visit as unvisited. The first rule still uses future information but permits the early event in the visited group. Only the second guarantees readmission-free time before the first recorded visit.

## Cold-read fixture

Use the synthetic referral counts in the `cold-read-manuscript-and-render` evaluation. Give the first figure reader only an exported graphic labeled “Attendance (%)” showing 80 and 70 and its short caption. A text-first reader gets the draft with both denominators. Keep the expected interpretations and subsequent versions away from both readers until their independent feedback is recorded.

For comparison after adjudication, the [worked figure](../skills/biomedical-publication-suite/assets/figure-example.png) and [its R source](../skills/biomedical-publication-suite/assets/figure-example.R) show both denominators. During the 1.2.0 evaluation, a figure-first reader initially interpreted the bars as percentages of all invitees. Readers of the revised text and export distinguished 80% versus 70% among people who booked from 40% versus 42% among all referrals. A second-round editor also caught wording that confused a smaller booking proportion with fewer bookings. Use fresh readings when rerunning this case and report what actually happened on that run.
