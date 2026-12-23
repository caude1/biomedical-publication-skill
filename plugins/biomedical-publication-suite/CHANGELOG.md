# Changelog

## 1.13.0 (2026-12-23)

The suite can look for published figures that solve a similar design problem, inspect the artwork and caption, and try different layouts using your own results. An optional search of the CNS Paper Figure Gallery finds overviews and results figures. Search terms are filtered locally within a selected public topic.

New runnable R examples show a recovery trial at two print widths and an assay matrix aligned to each patient's follow-up. The original referral example now keeps the comparison fixed when groups are reordered. A synthetic forest plot now derives its intervals from the counts using a documented method, changing four displayed limits in three rows.

An optional local tool renders color and grayscale PDF proofs and reports size and font embedding. Fresh readers can test the key comparison at the intended width before delivery. In a blinded one-column exercise both versions conveyed the estimates. Reviewers split on the layout, prompting clearer direction cues and extra space around confidence limits.

**How to use it**

- “Find published figures that show this kind of comparison, then design an original figure from our data.”
- “Show how the treatment difference evolves and make the primary visit easy to find.”
- “Align each patient's assay results with follow-up and keep missing measurements visible.”
- “Rework this figure for one column and check it in grayscale.”

## 1.12.0 (2026-12-23)

Near submission, one fresh reader can see just the title and abstract. The coordinating agent checks the study independently to tell whether the abstract hid an important finding, the comparison needs repair or another readership would benefit more. A replication that changes what clinicians can expect can carry the paper.

The publication and audit skills now trace early events and later treatment through the analysis, check which model coefficients support causal claims and explain how much a limitation could change the conclusion. Cover letters lead with the evidence. Replies to reviewers distinguish fixable omissions from missing information and point to the actual revisions. The suite also distinguishes an author's own drafts from confidential material received for peer review.

**How to use it**

- “Would a reviewer understand the contribution from my title and abstract alone?”
- “Check whether the analysis answers the question we ask in the paper.”
- “Write the cover letter around the finding that would change a clinician's expectations.”
- “Audit our response letter against the revised manuscript and flag any promises we haven't fulfilled.”

## 1.11.0 (2026-12-12)

Fresh readers now describe what they understood before suggesting changes. The suite finds the first misleading cue, checks definitions across text and displays, and cuts leftover defenses while keeping meaningful qualifications beside the findings. It preserves surprising results that readers understood correctly.

For difficult figures, the agent can compare layouts using published examples organized by the scientific question. Across the four skills, a promising observation can change the question itself. Literature discovery can follow disagreements across specialties and use Zotero notes and articles alongside independent searches, even without semantic indexing.

**How to use it**

- “Revise the abstract for a clinician seeing the study for the first time.”
- “Find a figure that shows what the average hides.”
- “Look beyond my saved papers for an explanation that would change our next analysis.”

## 1.10.0 (2026-12-12)

All four skills now look for consequential comparisons, unused information and simpler approaches during ordinary assignments. The agent follows leads within the scope of the work. It can recognize when an existing paper is ready, when a stronger question is within reach, or when further investment has little scientific upside.

For major project decisions, the coordinator recovers the intent behind earlier decisions across accessible conversations. An optional read-only local finder locates candidate transcripts by project name and aliases. Independent investigators and cold readers get fresh views of the evidence.

**How to use it**

- “Make this figure easier to understand.”
- “Clean up this notebook and preserve the analysis.”
- “Help me decide what to do with this study next.”

## 1.9.1 (2026-12-10)

Drafting and revision now include a final check for repeated sentence openings within and across nearby paragraphs. Recast echoes that distract the reader and keep parallel phrasing that makes a comparison clearer.

## 1.9.0 (2026-12-10)

Develop the most consequential scientific argument the findings can illuminate. Connect results across outcomes, time, populations, and related literature. Report measured results precisely and give promising explanations room in the Discussion, with their actual status clear. A meaningful clinical or descriptive insight can carry the paper on its own. Methods and lessons-learned articles remain available when requested.

The audit now looks for important interpretations the draft misses as well as claims it overstates. Exploration keeps broader hypotheses in view when an initial check answers only one part. Coding and figure guidance help readers see relationships across the results.

**How to use it**

- “Read these results together and tell me the most interesting scientific argument they support.”
- “Draft a Discussion opening that explains this unexpected pattern and connects it with the prior work.”
- “Audit our current story. Tell me where it undersells the data, which explanation is worth developing, and what evidence would change it.”

## 1.8.0 (2026-12-10)

Scientific Exploration is the fourth skill in the suite. It helps find a better research question in an unexpected result, compare explanations, and pick a small analysis that could change the next step. When the right test needs unavailable evidence, it identifies what is missing and what the evidence would resolve.

The writing skill now explicitly compares plausible organizing contributions and develops the most consequential one the evidence supports. Project audits look for overlooked strengths and informative follow-ups while the researcher keeps control of implementation and the primary analysis. The coding skill surfaces consequential patterns and keeps authorized exploratory work identifiable.

Early investigation can use hunches, rough plots, and informal checks. The audit register covers substantive new analyses and observations that change the interpretation. Evidence and reproduction effort grow when a result is relied on or shared. The researcher decides what to take forward and owns the final scientific claims.

**How to use it**

- “Look at these results with fresh eyes. What is the most interesting question they raise, and what could we check quickly?”
- “Audit this project and tell me which result we are underselling and which analysis could change the interpretation.”
- “Find the strongest evidence-supported story in this draft and show me how it should change the Discussion.”

## 1.7.0 (2026-12-02)

Audit the manuscript you will circulate against its sources, including repeated and grouped citations, captions, and uncited empirical claims. The report puts consequential discrepancies first, gives the source location and a proposed remedy, and states what was checked or could not be accessed. Source verification and an unaided cold read answer different questions.

Full audits now report the number of citation uses, links, and distinct reports checked. A primary reader recovers consequential evidence from the original source. An independent second extraction is available for ambiguous or conflicting evidence. Optional local helpers inventory citation candidates and read back exact text lines or table cells. In a blinded synthetic comparison, both versions recovered all seven issues. The new audit made its coverage explicit.

**How to use it**

- “Audit this Word draft, its PDF, and the supplement against the source folder. Give me the changes that matter before I send it to coauthors.”
- “Do these two studies really support the comparison in my Discussion? Check the population, time window, and adjustment model.”
- “This table was corrected. Recheck every use of its estimate in the abstract, figure legends, and supplement.”

## 1.6.0 (2026-11-18)

The plugin now holds three skills. Alongside the publication suite come **senior-investigator-audit**, which takes over an existing research project as its senior investigator (it reproduces the analysis, verifies every reported number, repairs errors, judges each analytic choice, runs only the analyses that earn their place, reorganizes the repository safely, and redrafts the paper), and **readable-scientific-code**, which writes and simplifies analysis code that its readers can follow and reproduce. All three use established packages and libraries by default and write custom code only for a stated reason. After an update, you now hear what changed since your previous version and how to use it.

- **senior-investigator-audit.** Works in its own `_audit/` folder and changes nothing in your project until you approve its recommendations, then implements exactly what you approved, archives instead of deleting, and proves the main analysis still runs. Construction choices (which variables define groups, cutoffs, exclusions, how groups are formed) are held to an airtight standard that does not depend on the outcomes, an arbitrariness review covers every choice a reader could take as arbitrary, lists of events are checked for missed events as well as false ones, and a result someone wants is reached only by an honest route.
- **readable-scientific-code.** Notebook-first, proportionate code for coursework and for exploratory and publishable analyses, with scientific choices kept visible and results preserved when code is simplified.
- **Established packages first** in all three skills: a standard task uses a maintained package or library, and a hand-written version needs a stated reason.
- **Update notes.** Right after you accept an update, and again on first use of the new version if you missed it, the agent tells you what changed since the version you had and gives a short tutorial.

**How to use it**

- "Audit my project in `<folder>`: verify the numbers, judge the analysis, and propose a reorganization." The audit reports and asks before it changes anything.
- "Which of our cutoffs and exclusions would look arbitrary to a reviewer, and what should we do about each?"
- "Simplify this analysis notebook so a collaborator can follow it, without changing any result."
- In Claude Code, call the new skills as `/biomedical-publication-suite:senior-investigator-audit` and `/biomedical-publication-suite:readable-scientific-code`; in Codex, as `$senior-investigator-audit` and `$readable-scientific-code`.

## 1.5.0 (2026-11-18)

New guidance on writing for a reader who has never seen the project, drawn from two long rounds of revising real manuscripts and stated as general principles for any paper. A new guide, `references/reader-friction.md`, sets the standard that a reader should never have to stop and ask what a phrase means, why the authors made a choice, or what a term refers to. It covers giving every number, threshold, period, or comparison that could look arbitrary its reason, spending space on what makes a result believable instead of on doubts the team resolved during the analysis, and the sentence and paragraph habits that cause friction, with a section on methods-heavy papers for clinical readers.

- **Sections.** The abstract ends on its take-home message and carries a limitation only when the conclusion would otherwise mislead. The Introduction states a hypothesis whose answer is not obvious and does not make the paper look redundant. The Discussion opens by orienting a reader who skipped to it, develops implications for the people who can act on them, works strengths into its points, and closes by tying the argument together before a lean, honest Limitations subsection.
- **Analyses in the paper.** Robustness and sensitivity analyses that only confirm a result go to the supplement or stay in reserve, while analyses a protocol, analysis plan or reporting guideline names are always reported, at least in the supplement; one that weakens a claim changes the claim. Analyses are labeled by role, prespecified and exploratory analyses are distinguished as ICMJE recommends, and nothing is called prespecified without a dated protocol. A bias known to act toward the null is explained where the result is interpreted, as a reason it cannot explain the association, never as support for a null result. Friction edits remove argument, never procedure.
- **Register and conventions.** Connectives that name a relation are welcome and varied; announce-then-enumerate sentences, taglines, coined metaphors, and one construction on repeat are flagged. The serial comma, no contractions or possessive apostrophes, paraphrase in place of quotation, effects on a scale readers can weigh, a label for every P value, and short parallel names for derived groups are now defaults.
- **Figures and tables.** One job per figure, counts that cannot be mistaken for percentages, counts and P values in forest plots by default, hierarchy through fill and weight, accurate labels and keys, decision trees that show what each branch means for the patient, a standardized-difference display for group similarity, and a table layout for reading.
- **Working with authors.** Proposed edits shown in context, a list of every change and unimplemented recommendation after a substantial revision, plain explanations of analytic results, a review-copy layout, warmer coauthor replies, and AI disclosures that are brief and describe what actually happened.
- **Examples and evaluations.** Seven new worked examples on the synthetic referral and staffing data, a first-time clinical reader for cold reads, and five behavioral evaluations.

## 1.4.0 (2026-11-17)

The skill now tells you when a newer version is published. About once a week, the first time it is used in a session, it reads the public version number, compares it with your copy, and if yours is older, shows the update command for Claude Code, Codex or a zip install and offers to run it. It never updates itself, sends nothing about you or your work, and keeps its note of the last check outside the skill folder. Set `BPS_UPDATE_CHECK=off` to turn it off.

## 1.3.4 (2026-11-17)

Updates now reach people who installed the plugin: each release is published automatically with a new version number, and the README explains how to receive updates in Claude Code and Codex. No change to the skill's guidance.

## 1.3.3 (2026-11-17)

One-line installs from GitHub for both Claude Code and Codex, tested in each, and the right handle for calling the skill after a plugin or folder install. No change to the skill's guidance.

## 1.3.2 (2026-11-17)

Released under the MIT License. The license text is at the repository root and in the skill folder.

## 1.3.1 (2026-11-17)

Install instructions point to the public repository, `caude1/biomedical-publication-skill`, and the manifests name the GitHub account as the author.

## 1.3.0 (2026-11-17)

- **Cold reads.** The multi-round workflow now runs by default on near-final manuscripts and figures. It says how to start readers that are actually cold (fresh subagents in a folder that holds only the reader's copy, launched together), adds a two-minute reader, a register reader and a newcomer reader, tells the coordinator how to weigh suggestions that would only add length or hedging, and ends with a short report of what changed and what was declined.
- **Figure house style.** Rewritten as the default look for new figures and stated plainly as guidance to apply by judgment. It now gives the purpose of the style, a fuller palette and type specification, number formats, and conventions for forest tables, trajectories, bars, heat maps, maps and flow diagrams. The journal's instructions and a manuscript's existing figure set take precedence. The worked figure moved into the skill's `assets/` folder so it travels with a standalone install. It was revised after two rounds of cold reads by fresh readers: a triangle end marker that read as an arrow became a circle, the forest axis gained direction labels, panel A now carries one inferential statement, and the legend left the image.
- **Main instructions.** Kept the shorter 1.2 structure and restored the points it had dropped: the three ways scientific prose misses a plain formal register, numbers in place of adjectives, a lean limitations section, no project vocabulary in deliverables, and the author's own edits as the statement of their preferences.
- **Supplements.** Restored the short, selective default while keeping the 1.2 additions on contrary evidence, access promises and venue files.
- **Worked examples.** Added three pairs on register, limitations and the conclusion, using the same synthetic referral data.
- **Conventions.** Restored the explicit P-value convention.
- **Tested by use.** A fresh agent given only the skill drew a subgroup forest plot and ran two rounds of cold reads on it unprompted. Its figure is included as a second worked example, and the gaps it reported in the guide (line-width units, axis titles, rounding, interaction tests, where the legend goes) are fixed.
- All illustrative sentences now use the synthetic referral and staffing examples. Three behavioral evaluations were added.

## 1.2.3 (2026-11-17)

Panel A labels each booking curve with its starting cohort size. The figure guide explains when starting counts suffice, when to show numbers at risk, and when visit counts describe participants assessed.

## 1.2.2 (2026-11-17)

Redesigned the synthetic worked figure with boxed panel letters, bold titles, and a table and forest plot comparing attendance among all referrals and among patients who booked. The curve annotations and shared figure legend use a print-journal layout. The R example derives the day-14 booking difference and confidence interval and the full-curve log-rank test from the same synthetic records. It exports a 300-dpi PNG and an embedded-font vector PDF.

## 1.2.1 (2026-11-17)

The package validator now accepts version-named installation directories while still detecting a mismatched plugin identity. A regression test exercises both cases in a copy of the installed package.

## 1.2.0 (2026-11-17)

- Condensed the main skill instructions and added a two-round cold-reading workflow for near-final manuscripts, figures, supplements, and responses. The coordinator checks independent interpretations against the evidence and sends revisions to fresh readers.
- Added optional figure house-style guidance, including print-scale typography, accessible series encodings, aligned forest tables, visit counts, and a runnable ggplot2 theme.
- Replaced the worked examples with synthetic, source-grounded examples covering referral denominators, nested odds ratios, temporal interpretation, qualified clinical implications, and reviewer responses. A journal maximum is now a ceiling rather than a drafting target.
- Added a procedure for reconciling author-edited Word drafts with a changing build source and preserving citation fields, comments, and computed values.
- Expanded reporting guidance for study-specific questions, clinical estimates, reviews and related reports. Added dated official sources.
- Corrected metadata replay and identity matching, missing ledger and record checks, confidence-bound handling, and detection of swapped values in labeled Markdown tables. Existing draft ledgers remain usable. The optional results-state column preserves the meaning of unreported or suppressed values.

## 1.1.0 (2026-11-17)

The skill now reviews prose by reading and reserves helpers for facts a machine can settle.

- `SKILL.md`: a default seven-step sequence; a stated target register (plain and formal, neither performed, loose nor convoluted); rules that every comparison names its comparator and every percentage its denominator; lean limitations and restraint in pre-answering objections; a section on working with the author; routes for supplement pruning, word-limit cuts and conventions; a sharper description.
- New `references/prose-register.md`: a by-hand register review organized by manuscript section, with the forms that are earned in scientific prose, rules that protect the science during a register edit, and a newcomer read after a reanalysis.
- New `references/biomedical-conventions.md`: how to word an effect, number and unit presentation, nomenclature, and language about people.
- New `references/worked-examples.md`: eleven synthetic before-and-after pairs.
- `publication-surface-standard.md`: figure design, tables and supplement economy.
- `manuscript-length.md`: cut to a limit by reorganizing before trimming.
- `section-and-artifact-guides.md`: conclusion, Discussion space, abstract methods and title precedent.
- `revision-response-and-submission.md`: cover letters, coauthor correspondence, and treating simulated review as input.
- `literature-intelligence.md`: official or primary sources for facts that are not research findings.
- `publication_qc.py`: discourse markers ("Notably", "Importantly", "Moreover") are no longer flagged.
- Packaging: a Claude Code plugin manifest, a portability check in the validator, seven new behavioral evaluations, and a test workflow.

## 1.0.0 (2026-09-05)

Redesign around scientific reasoning and editorial judgment: publication-reader perspective, narrative framing, length planning, evidence and claim control, review methods, statistical reporting, optional audit helpers, and behavioral evaluations.

## 0.1.0 (2026-06)

Initial release.
