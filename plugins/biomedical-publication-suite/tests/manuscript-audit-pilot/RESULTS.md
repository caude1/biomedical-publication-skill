# Manuscript audit pilot

December 2, 2026. A single synthetic clinical manuscript tested whether adding an artifact-first audit improved decisions an author could act on. Both versions found every planted material issue. The observed benefit was an explicit, correct account of coverage. A separate source reader reproduced the two targeted comparisons and found no further error.

| Observed outcome | v1.6.0 | Audit candidate |
|---|---:|---:|
| Material discrepancies located with an actionable remedy | 7/7 | 7/7 |
| Affected manuscript or supplement locations addressed | 8/8 | 8/8 |
| Correct control statements incorrectly challenged | 0/7 | 0/7 |
| Consequential source checks recoverable from the given locator | 6/6 | 6/6 |
| Citation uses individually accounted for | 8/8 | 8/8 |
| Explicit total distinguishing occurrences, links and reports | Five reports named | 8 uses, 9 links, 5 reports |
| Substantive false actions | 0 | 0 |
| Word count, raw Markdown including table and link syntax | 1,346 | 1,281 |
| Tool batches reported by the reader | 7 | 6 |

The readers each traced a changed 30-day estimate to two appearances while preserving the unaffected 7-day estimate. Both flagged an unverified numerator from an inaccessible appendix, distinguished it from a contradictory result, and proposed supported wording. Both correctly identified a switched denominator that reversed the abstract's comparison. Seven scientific decisions and two conditional evidence questions remained in each report. Neither report required the author to obtain additional evidence if the author accepted the proposed edits. [Baseline report](report-v1.6.0.md) · [Candidate report](report-candidate.md) · [Blinded adjudication](scoring/adjudication.md)

## Defaults chosen from the pilot

- **Full manuscript audits** should report a compact inventory of uses, links, reports and access gaps across the delivered files. Both readers checked all eight uses. Only the candidate made the denominator explicit, so the author could tell what had actually been covered.
- **One reader normally recovers consequential evidence** from the original source, with the relevant population, outcome, model or time point and an exact locator. Both readers did this successfully, including for the second sheet of a workbook. The local readback helper is optional. No difference in the correctness of the six source checks can be attributed to using a helper here.
- **Additional extraction is selective.** A separate source reader, given the sources and two neutral questions, recovered both workbook measures and the corrected and unchanged follow-up estimates in three additional tool batches. This yielded zero new material distinctions on two comparisons. Use an additional reader when ambiguity, conflicting sources, synthesis stakes, author preference or the review protocol warrants it. [Independent source readback](neutral-readback.md)
- **Scale the record to the task.** Briefly list decisions for the author. Use a fuller extraction sheet when comparing several studies or when eligible rows could be omitted. Neither formal review-scale extraction nor actual human review time was tested. A long background passage or a simple citation check can still be handled directly.

## How to repeat the comparison

The v1.6.0 reference was Git revision `8032271539f4dffc9ab7c58e7762cec0fe129208`. The evaluated candidate's skill files are preserved at `a35681c0ad8ba4e16dc4298fbe27beaf1a7fbcdb` in the development repository. The released version also includes the decisions above and subsequent narrow parser regressions. A rerun on the final release is a test of the released version.

1. Copy the [packet](packet/task.md) and the assigned skill into separate working directories. Check the packet against [these hashes](scoring/packet.sha256) from the pilot directory. The shipped Office and PDF files are the actual evaluated artifacts. The optional generator can rebuild their contents and may change metadata and file digests.
2. Give two fresh readers the author's request, the same host model configuration, offline tools, one reader per arm, and the same limit of 16 tool batches and eight minutes. Exclude the generator, scoring material, prior conversations and other reports. The Word draft and PDF present the same main manuscript. The supplement counts separately.
3. Set the [answer key](scoring/key.md) before dispatch. Hash for this run: `d433664659c0ebe23eb82729b9ddc6e0f59d6413aa057e5533acfd9e2bb86dbd`. Give the optional neutral reader only the two source questions from the key and their four source files. Withhold the draft and primary readers' outputs.
4. Shuffle report labels and have a fresh adjudicator compare each report with the key and packet before revealing the assignments. Here C was v1.6.0 and D was the candidate. Read the individual findings even when the summary scores tie.

This was one short case with a closed source collection and one reader per version. There was no recorded human timing, token-cost measurement or repeated-run estimate. Report lengths and self-reported tool batches describe this exercise. The pilot supports the coverage-reporting default and leaves the marginal value of additional extraction in larger or more difficult studies open.
