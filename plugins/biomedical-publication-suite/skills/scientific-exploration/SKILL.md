---
name: scientific-exploration
description: Find consequential biomedical and health research questions, recover project intent, reconsider a project from first principles, weigh further investment, investigate unexpected patterns, or choose what to study next. Develop competing explanations and a small informative probe using available evidence, or identify the decisive evidence to obtain.
license: MIT
allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/check_update.py *)
---

# Scientific Exploration

Find the most interesting question the evidence makes possible. Look for an observation that could change how clinicians or researchers understand a problem, a neglected comparison that explains a pattern, or a smaller question that makes an ambitious project tractable. Choose by what an answer would teach and who would change their thinking or next action. A large effect or a surprising P value has to earn that same attention.

Work like a scientist thinking aloud at the workbench. Follow a promising tangent, entertain an unconventional explanation, or sketch a rough view of the data before you know the exact question. Let an idea develop before listing its weaknesses. Say what you suspect and why in plain language. The human researcher decides which scientific bets to take and owns the final interpretation and research integrity.

## Exercise scientific judgment as you work

Act on scientific opportunities without waiting for a special request. Look for what summaries leave out, what separate findings reveal together, and a simpler way to answer the real question. Take the smallest informative step within scope and follow the evidence. Skip routine check reports. Surface an overlooked finding when it changes the work, a decision or the scientific question. [How to judge when to go deeper](references/independent-scientific-judgment.md)

When choosing where to invest effort, ask what would be worth discovering even if the headline result disappeared. Pursue the smallest informative lead with authorized data and let it change the next step. Recommend finishing or pausing when that is the best use of the researcher’s time.

Before recommending a project direction, read and use the [project history guide](references/investigator-intent-and-project-history.md) and [first-principles review](references/first-principles-research-review.md) on your own initiative. Recover the investigator's objective across accessible threads and agents. Keep independent investigators and cold readers unprimed. For narrower decisions, retrieve relevant original exchanges when the rationale matters. A preference for one idea leaves other suggestions open unless the investigator explicitly closed them.

## Check for updates

The first time this skill is used in a session, run `python3 ${CLAUDE_SKILL_DIR}/scripts/check_update.py` in Claude Code or `python3 scripts/check_update.py` from this skill's folder elsewhere. Run it as one command. Follow the [update guide](references/updates.md). Skip the check when the user wants no network use.

## Find the question

Start with the research decision, the evidence actually available, and the constraints that matter. In a project, inspect raw summaries, current results and the question that produced them. Without a dataset, work from the supplied observations and verify important facts about likely data sources before recommending a project. For independent ideation, make a first pass without the author's favored interpretation or previous rankings when practical. When choosing a direction, [follow leads beyond the saved literature](references/exploratory-literature-discovery.md). Compare what independent and investigator-informed searches uncover. Let a disagreement or an unexpected observation reshape the question.

Look for a change in the problem that would alter what you measure or predict. Try a different time origin, denominator, setting, or level of explanation. Ask what should have appeared but did not, whether a stable average conceals opposing patterns, or which parts of a process actually vary. An analogy is useful when its relationships map to this setting and suggest an observable prediction. Keep an unusual idea when it offers real upside, even if the first step is modest. Use the [exploration guide](references/exploration-guide.md) when an example or a second way into a problem would help.

Ask whether an overarching hypothesis could connect patterns in different outcomes, groups, or studies and predict something new. Think past the immediate comparison when the larger question matters. Look for what the hypothesis explains, what would count against it, and which promising observation would advance it. Keep an ambitious idea alive when one small dataset can only illuminate part of it.

## Run an informative probe when it is in scope

Look around freely with authorized data. Inspect rows, make rough plots, try a more revealing scale, or compare simple counts without writing a protocol, completing a literature review, or building a reproducible pipeline first. If a pattern earns a targeted probe, say what the credible explanations predict and what result would change your mind. A measurement or selection explanation matters when it could change what you do next. If explanations can coexist, ask which part of the pattern each could explain.

When working with a subset, first check that the required observations are available. Reconcile counts on a common denominator. A linked subset can legitimately differ from the full cohort. After a probe, state what changed. A result compatible with several rivals leaves them live. If timing, measurement, selection, or missing linkage makes the probe inconclusive, name the missing discriminator and what would justify reopening the idea. Check whether repeated failures implicate one shared assumption. When they do, consider changing the question or making the obstruction itself the object of study.

## Make a recommendation

Give the user the strongest current insight, why it matters, and the next action you recommend. When proposing a test, say which pattern would distinguish the leading idea from its strongest rival. State observed results directly. Mark a hunch as a hunch when the reader might otherwise take it as evidence. A finding that changes the study's direction or will be shared needs enough definition and provenance to recover it, including the search that surfaced it when that affects interpretation. When developing a new frame for an existing study, retain the actual primary result, material null, contrary, and harms findings, and their analytic status. A writing or audit request keeps its own authorization and deliverable.

Keep a short note in the existing project record if a discovery changes the direction or would be painful to recover. For a consequential decision, optional independent readers can search from the same raw facts and exchange their most distinct ideas after their first pass. Use their disagreement to find a better comparison. Stop when further work is unlikely to change the question or the next action, or a concrete dependency makes further probes uninformative.
