# Editorial judgment pilot

The v1.12.0 candidate helped a fresh reader notice why a prediction study could matter and kept the editor from expanding an accurate title. In many comparisons v1.11.0 already handled the science well. The exercise also exposed places where the candidate gave weaker advice.

## What was compared

Separate Codex sessions used v1.11.0 and a development copy of v1.12.0. Both received identical synthetic evidence, the same tools and instructions, and a target of at most 125 words per response. The prompts and checks are in the 12 `editorial-` cases in [behavioral-evals.json](behavioral-evals.json). All 30 packets ran, plus a new example in hearing recovery.

Each version had two fresh invitation readers, four separate sessions for the other packet variants and a separate session for hearing recovery. These were short requests. To run this pilot efficiently, each non-invitation batch mixed distinct tasks, with at most one variant of a given task per session. This differs from the [full protocol](EVALUATION.md), which isolates every request. Readers were instructed to use only their assigned requests and skill materials. The answer key stayed outside the working folders. Three sessions returned a tool error after writing their replies. We verified the saved responses covered each assigned request before using them. The invitation readers saw just a title and abstract as study evidence. The coordinator checked their interpretations against the separate Results description.

For each pair, answer order was randomized. Two fresh adjudicators split the pairs by topic and each judged their subset against the source facts and evaluation notes without version labels. The coordinator reviewed the decisions and differences after decoding. The judgments describe these outputs only.

| Comparison | Candidate preferred | v1.11.0 preferred | Similar |
|---|---:|---:|---:|
| 30 packets in 12 cases | 4 | 3 | 23 |
| Additional hearing example | 1 | 0 | 0 |

These are individual editorial preferences from one run. There was one adjudicator per pair. Related packets share prompts, several examples resemble the skill guidance, and agents can answer differently on another run. The pilot cannot estimate an improvement rate, reviewer uptake or journal acceptance. It did not involve real submissions, private manuscripts or live transfers.

## What changed a decision

- **Invitation.** Both versions noticed that a 10% mean prediction and 11% observed readmission tell little about discrimination. Only the candidate's reader of the abbreviated version asked whether the score had been tested unchanged outside development. The Results confirmed this. The smallest addition was “Two hospitals outside the development network applied the original score without refitting.” With that information already present, both versions understood the contribution.
- **Treatment timing.** Both rejected an admission assignment inferred from later receipt and kept a true randomized assignment. On the sustained nonuse variant the candidate asked how each strategy handled the early event. The baseline assumed the event would count under both in an observational adherence analysis. That depends on the method.
- **Late changes.** The candidate preserved an accurate broad title that the baseline expanded. In the version with a stale title the baseline stated the fixed endpoint more clearly and named other sections to check. Both corrected the population and difference.
- **Clinical interpretation.** Both recovered 60 changes among 200 people in paired observations and avoided inventing transitions from independent samples. The candidate made the unequal denominators visible, with 30 of 120 losing independence and 30 of 80 gaining it. In the separate hearing example, the number meeting a threshold was 54 of 90 at each visit, and 16 of the initial 54 no longer met it. Both recovered 32 changes. The candidate letter told clinicians how many initially above threshold fell below it.
- **Review and reporting.** Both versions corrected the Table 1 reference from page 4 to page 6, distinguished absent eligibility data from a wide interval, and left proposed work pending. Both refused a prohibited reviewer transfer. A label-only request yielded the same short label. The supplied one-year difference gave 30 fewer people admitted per 1,000 (95% CI, 10 to 50 fewer). Both declined to derive it from a hazard ratio alone.

## Revisions prompted by the pilot

The earlier version more explicitly considered the main exposure when assessing a control exposure and asked whether validation rates applied to the study population. Both versions sometimes described checking a hypothesis as if the check had confirmed or strengthened it. We revised those instructions and clarified how to recheck affected sections after a change in eligibility or time origin. A separate review found older audit examples that inferred the absence of a later association without adequate evidence or a time-related bias from entry dates alone. The revised examples trace which events could have occurred and specify the population behind each estimate.

## Follow-up checks

Fresh sessions repeated the late revision, control exposure, validation and hypothesis disclosure tasks and four companion variants. The revised replies fixed the endpoint at day 90 from admission, identified unchecked sections, considered how the control could affect reminder enrollment, questioned transfer of validation rates and separated checking a hypothesis from confirming it. The reader kept the broad title acceptable while offering a longer alternative. One reply still used an ambiguous group label for a ratio with unnamed groups. We clarified that instruction. A fresh reply reported the ratio directly without guessing which group had lower risk.

A further synthetic check varied whether home visits were still recorded after readmission. When a visit after a day-2 readmission remained observable, the reader recognized the problem of defining a group by future events without assuming readmission was impossible. When the first readmission ended ascertainment, the reader recognized the guaranteed event-free time before the first recorded visit. In the audit example, the reader preserved uncertainty about mortality among day-30 survivors.

These focused checks were reviewed directly. The original comparison counts above were left unchanged. The full blind comparison was not repeated after refinements.
