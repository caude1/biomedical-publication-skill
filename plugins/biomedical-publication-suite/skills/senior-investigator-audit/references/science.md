# Judging the science and extending it

Read this before steps 4 and 5. Judge whether the analysis is sound, then ask what the findings can reveal together and which additional evidence would change that account.

## Contents

1. The question and the central claim
2. Reviewing analytic decisions
3. The first objection
4. Unexploited strength
5. Extend: where to look
6. Choosing what to run
7. Robustness that earns its place
8. Surprising results
9. Literature
10. Fatal flaws and salvage

## 1. The question and the central claim

Reconstruct the intended question from dated plans and the actual comparison from the code and outputs. In plain language, who entered, what was compared, which outcome mattered, over what period, and what quantity was the study meant to estimate (the estimand)?

- **Is the question the one the analysis answers?** The common failures are a causal question paired with an associational analysis, an individual-level question asked of aggregate data, and a prediction question answered with an explanatory model.
- **What is the larger question these findings illuminate?** Examine whether an underlying process brings together several findings, an unexpected pattern exposes a gap in the usual account, or the same pattern appears in distinct settings. Specify the empirical question the analysis can answer, then develop the larger interpretation from it. Propose material changes of frame or primary analysis for the user's decision.
- **What would change a reader’s mind?** A replication may resolve conflicting estimates or show whether a finding travels to a population that matters. Explain what readers could infer before this study and what they can infer now, even when practice stays the same.
- **What needs repair?** A retrospective plan or manuscript may misstate the intent. If the text calls every study a trial but the code includes observational studies, use the intended eligibility criteria to decide whether the code, wording or both need repair. Changing the question is a reframing.
- **Don't lock onto a frame.** Compare two or three framings (the inherited one, the one the strongest result suggests, the one a clinician would care about) before settling. Early frame-lock is a characteristic failure of agent-run research. Nothing obliges the audit to approach the problem the way the original analysis did; for a consequential choice, generate genuinely different approaches and compare them before recommending one.
- **Build on what was approved.** When coauthors or a PI approved an earlier version, its framing, structure and wording are an asset. Keep what the evidence still supports, change what it does not, and say why each change was needed.

## 2. Reviewing analytic decisions

For each substantive decision, ask three things. Was it right? Is there a clearly better alternative? Would the alternative change what you would write? Act only when all three point the same way, and record each in the decisions table of `_audit/REPORT.md`.

| Decision | What goes wrong | Alternatives that are often clearly better |
|---|---|---|
| Design | Causal question with no explicit comparison | Specify feasible alternatives and the assumptions needed to estimate their effects |
| Population | Selection based on future exposure, survival or outcome | Recover the eligible population at entry where possible and assess who was missed |
| Exposure | Future treatment used to classify earlier follow-up | Trace treatment and events against each strategy below |
| Outcome | Ascertainment differs by exposure; competing events ignored | Cumulative incidence with competing risks; a validated definition |
| Covariates | Mediators or colliders adjusted; arbitrary categories | An adjustment set from a causal diagram; splines for continuous confounders |
| Model | Poisson on overdispersed counts; a linear model on a bounded outcome | Negative binomial or quasi-Poisson; a model matched to the outcome type |
| Inference | Clustering ignored; few clusters; many unadjusted tests on confirmatory claims | Cluster-robust or wild-bootstrap inference; one prespecified primary test |
| Missing data | Complete-case analysis with substantial, informative missingness | Multiple imputation with the outcome in the model |
| Subgroups | Separate p-values compared | One interaction test, justified in advance |
| Prediction | Discrimination only; no internal validation | Bootstrap optimism correction, calibration, and a decision curve |
| Presentation | Relative effects alone or unfamiliar units obscure the clinical stakes | Use meaningful units. Where estimable, pair relative effects with absolute risks for the same population, comparison and horizon. Give uncertainty for the difference itself |

Record choices that were wrong or clearly improvable. Use the alternatives as leads to investigate.

### When treatment can start during follow-up

Trace two histories through the actual code. For example, compare starting within a week with deferring for at least a week. Locate eligibility, strategy assignment, time zero, follow-up and any allowed delay. Track which group receives each event and day at risk, including censoring. If people can enter repeatedly, check how the analysis accounts for that dependence in its uncertainty estimates.

- A patient eligible Monday plans to start Friday and has an event Wednesday. Just before the event, either strategy still fits this history. How does the analysis count the event under each? Check for classification by future treatment. Calling the wait immortal for this endpoint requires that the event would have prevented entry into the treated group.
- A second patient starts during week two. Deferring for one week allows this. Sustained nonuse does not. Which comparison does the code implement, and how does it handle departures from the strategy?

A landmark analysis asks about those still eligible at a later date. Name that population and the early outcomes it excludes. A time-varying exposure can reallocate person-time but still leave confounding unresolved. If entry dates, untreated people or early outcomes are missing, identify which question remains answerable and whether it requires a new analysis. Relabeling a biased estimate as descriptive cannot recover the missing comparison.

### Construction choices must be airtight

The choices that build the analysis (which variables define the groups or enter the model, thresholds and cutoffs, distance or time windows, exclusions, how groups are formed or combined) decide the result as much as the model does, and a reader who cannot see why they were made assumes they were tuned. Hold each consequential one to this standard:

- **Rules, not picks.** A selection from many candidates is a written funnel that accounts for every candidate (eligibility, data-quality rules, the construct each one measures, one measure per construct when the method requires it), run as code. A hand-picked list of plausible variables is not a justification, however sensible it looks.
- **Outcome-independent grounds.** Take the rules from an external framework, the field's standard practice, the cited literature, or the version the coauthors approved, and decide and record them before the outcome models are read. Where a grouping must be fixed before outcomes, write the outcome tables without reading them until the grouping is settled. This is the honest route, and it is also what makes the paper convincing.
- **Principled values.** A cutoff comes from the literature, a standard (a regulatory distance, a guideline threshold), or a round value with a stated reason. A gradient needs at least three levels with stated spacing and a test for trend that scores each level by its median or enters the measure continuously. Two nearby cutoffs without a gradient argument add little.
- **Every model term motivated.** Each fixed effect, trend or interaction has a reason. A term that is standard and reasonable a priori needs no defense in the paper; one that is not gets its reason, and the audit checks what the estimate looks like without it.
- **Exclusions decided on prior grounds.** Data are not excluded on grounds that exist only after seeing the results; such an exclusion becomes a sensitivity analysis. A sensitivity analysis that drops units follows a principle (leave one out, a stated influence measure), never "the two largest".
- **Edge cases by rule.** An absurd record (a clinic counted as open in a year in which it saw one patient) is handled by a written rule that applies to every unit, not by an exception for the one case noticed.
- **The range of reasonable alternatives.** Test each consequential choice against the reasonable alternatives and keep the result as a check on how much the conclusion depends on it, in the register and, if a plan or guideline calls for it, the supplement. If the choice cannot meet this standard, change it (with the user's approval) rather than defend it.

**Arbitrariness review.** Prioritize choices that could change the result, interpretation or reproducibility. Recover the actual basis and consider how reasonable alternatives would affect the conclusion. Ask how advocates for a larger effect and a null would choose among defensible options. This tests dependence on choices. Keep a record of result-informed decisions. In the manuscript, describe routine procedures and explain consequential choices briefly.

**When a particular result is wanted.** When the author or a PI asks for a specific result (a number of clusters, a significant estimate, a smaller interval), lay out the honest routes: a stated analytic choice with its fit or cost disclosed, the result framed as a hypothesis and tested as one, or a construction rule decided before outcomes are read. Decline a search across specifications until the wanted result appears and is presented as data-driven, and say why in one sentence.

## 3. The first objection

Identify the most credible challenge to the main interpretation and what would settle it. Consider whether a different comparison, such as an active comparator or a within-person analysis, addresses that threat more directly than further adjustment. Check whether the design already addresses it. Separate a reporting gap, an imprecise estimate and a missing observation essential to the comparison. Choose the most informative check for the actual threat.

- **Quantify plausible bias.** Use validation data, observed missingness or relevant external evidence to bound assumptions. Check that validation rates apply to this population, measurement process and period. Account for uncertainty in those rates. Show which scenarios would change the clinical conclusion. Establish the conditions for any claimed direction of misclassification bias. If inputs are unavailable, name the missing information and what it could change.
- **Negative controls.** Choose one only when it plausibly shares the suspected source of bias. Explain why the exposure should leave a negative-control outcome unaffected, or why a negative-control exposure should leave the study outcome unaffected. For a control exposure, trace indirect paths through the main exposure. Explain how to account for the main exposure without creating new bias. Specify the concerning pattern and whether the interval is narrow enough to distinguish it. A near-null estimate speaks only to bias this control could detect. An association may also reflect a failed control assumption.
- **Unmeasured confounding.** An E-value describes a threshold for confounding to explain an association. It cannot tell how common or strong the actual confounder is. For a risk ratio R, invert values below 1 and use E = R + sqrt(R × (R − 1)). Repeat for the confidence limit closest to 1, using E = 1 when the interval includes 1. For odds or hazard ratios, justify any approximation or conversion to the risk-ratio scale.

If a concern defeats a specific claim, identify what survives and what needs redesign (section 10).

## 4. Unexploited strength

Earlier agents undersold as often as they erred. Look for:

- Results already in the outputs that the paper never states: a dose-response gradient, a clinically important subgroup with a real interaction, an absolute difference that makes the effect tangible.
- Design strengths described apologetically or not at all: national coverage, long follow-up, a natural experiment, linked data, a validated outcome.
- A place where this study settles a conflict in the literature.
- **A rule a clinician can use.** When the product of the study is a classification, score or model, check whether a short rule applied at the point of care reproduces it, and report its agreement (κ) or, for a prediction rule, its discrimination and calibration, with the exact weights in the supplement. Prefer the simpler rule when its cost is small and stated. Translation of this kind often strengthens the contribution more than another robustness check.
- **Effects in units readers can weigh.** A conditional odds ratio from a mixed model, or a coefficient on a transformed scale, can hide the size of a real effect; model-estimated means, probabilities, or differences on the outcome scale make it visible.

Each of these can strengthen the paper without a single new model.

Compare the inherited story with the strongest credible alternative. Bring relevant patterns and prior observations into the same argument. A rise in early appointment offers alongside flat completion, for example, can raise the question of where barriers occur along the care pathway. Check where that interpretation fits and whether an alternative accounts for the same observations. Use quick checks in the working copy to explore the pattern. When a substantive analysis earns its place, compare what the explanations predict and register the discriminating comparison before running it. If answering the question requires an unavailable linkage or follow-up, name it and preserve the hypothesis at its true strength. Use scientific-exploration when the task is to choose a new research direction.

## 5. Extend: where to look

These are places to look, not a checklist. Each lead becomes a candidate only if it passes the earn-its-place test.

- **Variables collected but never used** (`python3 $S/column_usage.py --root _audit/work --profile`), especially ones that measure a mechanism, a dose, a timing, or a better-measured version of the exposure or outcome.
- **Subgroups with a mechanistic or clinical reason to differ,** tested with an interaction. Never a sweep.
- **Outcomes collected but unanalyzed,** or a more clinically meaningful version of the outcome.
- **Dose-response and timing.** Ask whether the timing or gradient helps distinguish competing explanations, including selection into treatment.
- **Mechanism,** through mediation only when the temporal order and assumptions hold.
- **Alternative framings** of the same data that answer a more interesting question.
- **Secondary hypotheses** the data test cleanly.
- **External data** that sharpens the contribution: an external validation cohort, public benchmarks, national rates for context.
- **Recent literature** that the data can confirm, extend, or contradict.

## 6. Choosing what to run

For each substantive new analysis, write the earn-its-place statement (question, how the result would change the paper, decision rule), then estimate its cost and the chance its result is informative. Quick descriptive checks can help choose that analysis. Record the ones that materially affected the choice or interpretation.

- Rank by how much the result could change the paper, not by ease or by count.
- Choose the few that fit one story. A good set answers the questions a reader asks in sequence after reading the central finding: Is it real? How big is it? For whom? Why?
- Run them in `_audit/work/analysis/sandbox/` and record every result. Integrate only those that change the paper; everything else keeps its one line in the register.
- If an analysis cannot be run as registered (a model will not converge, a variable turns out unusable), record that as its result. Do not quietly substitute a different analysis under the same entry.
- **Analyses that classify records** (counting which trials registered an outcome, which notes mention a symptom) need their coding rule registered with the question, before any record is read. Code flags candidates and every flag is confirmed by reading. Borderline records are listed by ID with the rule's decision, and the count is also given with them included. One rule shared across related analyses keeps their results comparable.
- Use the field's standard measures. Do not invent metrics, composite scores, or indices; agents do this, and readers distrust it.
- A heterogeneity split is not a robustness check. Pursue a subgroup only as its own question with its own reason.

## 7. Robustness that earns its place

Run one or two checks, each aimed at a specific threat to the identification or measurement of the central estimate. A check shows how much the conclusion depends on a choice; it does not decide which choice is right. If a check moves the estimate a lot, report the dependence plainly and decide the primary analysis on scientific grounds (a change of primary analysis is a recommendation for the user). For a sensitivity analysis of the primary estimate, ask all three questions (Morris, Kahan and White's test for sensitivity analyses):

1. Does it answer the same question as the primary analysis?
2. Could it reach a different conclusion?
3. If it did, would there be genuine uncertainty about which result to believe?

A different question deserves assessment as a secondary analysis. A negative control serves a separate purpose by probing a possible bias. Judge it by the assumptions in section 3.

Compare magnitude, precision and compatibility with clinically material effects. If an interval just crosses the null, report any change to a formal decision and judge the scientific implication separately. Before attributing a shift to timing, check whether the population, target or scale also changed. A hazard ratio and a risk ratio answer different questions.

- **Review the existing battery, not only what to add.** Recommend which inherited checks to drop, narrow, or keep in reserve; a paper with fewer, sharper checks reads as more confident. A check run only to answer an internal or anticipated reviewer question, with an inert result, stays in the register and the report, not in the paper, unless a plan or reporting guideline names it.
- **Change one assumption per check.** When several change at once, a shift cannot be traced to its cause.
- **Check the core estimate,** not every coefficient in the model. Choose any alternative covariate set for a structural reason, not by rotation.
- **Prefer a check that could plausibly fail.** A check that cannot fail cannot persuade.
- **Report each in a sentence in Results,** with a supplementary table if needed. Never as a battery; supplementary material is not a place to park everything that was run.
- **Specification curves and multiverse analyses** are justified only when the central finding hinges on choices that are genuinely arbitrary among equally reasonable options, and then as one figure. When one option is clearly best, varying it only buries the answer among worse alternatives.

## 8. Surprising results

AI-driven research fails in a characteristic way: a bug gets reframed as a surprising finding. Before a surprising new result leads anything:

- rerun it from a clean state;
- inspect the raw rows that drive it;
- recheck the coding of every variable it involves;
- make sure it is not carried by a handful of observations or a data artifact (a coding change in one year, one site, one batch);
- check that it has a sensible explanation, or say plainly that it is unexplained.

A surprising result that survives this deserves prominence. One that has not been through it deserves none yet.

## 9. Literature

Use the available tools (PubMed, scite, paperclip, web search) to answer three questions:

- Has recent work already shown this?
- Does recent work contradict it?
- What is the best comparison number?

Look also for work that explains a different part of the pattern, including across neighboring clinical or scientific fields. Verify the specific findings you bring together. The explanation tying them to this study may be new and should be presented as the authors' interpretation or hypothesis.

Cite only what you retrieved, check for retractions and corrections, and verify every DOI or PMID. Describe what the study adds to the closest evidence. Claim priority only when it matters and the search supports it.

## 10. Fatal flaws and salvage

A flaw is fatal when the central finding is invalid and no fix or redesign within the available data recovers it. Examples:

- exposure measured after the outcome, with no way to repair the timing;
- an outcome defined partly by the exposure (circularity);
- a comparison group that is structurally incomparable in a way no design or adjustment addresses;
- data that do not contain the population the question is about;
- an "effect" that is an artifact of how the data were built.

Try a feasible repair before declaring a claim unrecoverable. Distinguish losing the original claim from losing the scientific contribution. Explain how a repair changes the estimate, uncertainty or interpretation.

Start with the clinical or scientific question that remains worth answering. Look for a credible descriptive finding that changes an expectation, a different question the same data can answer, or a feasible new observation that could settle the most consequential uncertainty.

If those avenues leave little scientific contribution, say so and recommend a sensible next step, such as folding the work into a related project. A substantive methodological contribution can be offered as an option for the author when it stands on its own. Write in that genre when the author asks for it.

Present the flaw and the salvage in the report, as the first recommendation. Do not carry out the salvage without approval.
