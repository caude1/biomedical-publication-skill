# Biomedical Publication Suite

Turn a biomedical study folder into the paper it is trying to become.

Biomedical Publication Suite is a plugin of four Agent Skills for biomedical research:

- **biomedical-publication-suite** helps a coding agent review a study folder, understand the analysis outputs, find the strongest scientific story, decide what belongs in the paper, and draft or revise publication-ready materials.
- **senior-investigator-audit** takes over an existing research project as its senior investigator. It reproduces the analysis, verifies every reported number, repairs errors, judges each analytic choice, runs only the few new analyses that earn their place, reorganizes the repository safely, and redrafts the paper. It changes nothing in the project until you approve its recommendations.
- **readable-scientific-code** writes and simplifies analysis code (notebooks first, then scripts where they fit) that its readers can follow, explain, and reproduce, without changing results.
- **scientific-exploration** finds consequential questions, develops competing explanations, and chooses a small informative probe or identifies the decisive data to obtain.

See how the suite [tests what a reader understands](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/reader-friction.md), [chooses a figure by the comparison it reveals](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/scientific-figure-conception.md), and [follows scientific disagreements beyond saved papers](plugins/biomedical-publication-suite/skills/scientific-exploration/references/exploratory-literature-discovery.md). Zotero is optional. Its notes and annotations can lead back to the original evidence.

A routine edit can reveal a better scientific question. Each skill [follows those leads within the assignment](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/independent-scientific-judgment.md). For decisions about a project's direction, the coordinator [recovers the original discussions across accessible agents](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/investigator-intent-and-project-history.md) and [weighs the scientific return from further work](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/first-principles-research-review.md). An optional local transcript finder uses ripgrep and zstd for compressed records. It lists candidate paths and search gaps.

The skills use established packages and libraries by default and write custom code only for a stated reason.

It is built for real research projects with figures, tables, model outputs, notes, partial drafts, reviewer comments, journal instructions, and messy intermediate files. The goal is not to summarize everything in the folder. The goal is to help the agent write like a careful biomedical author: clear, accurate, confident where the evidence supports confidence, and honest about what still needs author review.

Before a near-final manuscript or figure is handed over, [fresh readers](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/cold-reader-rounds.md) read the draft or rendered figure independently. The main agent weighs their feedback against the evidence, revises and gives the result to new readers. The [figure house style](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/figure-house-style.md) adapts to the comparison, the project and the target journal.

Near submission, one fresh reader can judge the title and abstract alone. The coordinator [checks the comparison](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/manuscript-evidence-audit.md) against the actual analysis and uses the evidence to sharpen the [cover letter or reviewer response](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/revision-response-and-submission.md). Try “What would an outside reviewer think we found, and does the analysis support it?”

For an open research question, try: “Read these results independently. What is the most consequential question they raise, and what could we check quickly?” The [Scientific Exploration skill](plugins/biomedical-publication-suite/skills/scientific-exploration/SKILL.md) can also help when a project stalls or an unexpected result suggests a different question.

For an empirical manuscript, the suite looks for what the findings explain together. It can connect your results with prior work, develop a testable hypothesis in the Discussion, or show why a descriptive clinical finding changes expectations. [Narrative guidance](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/narrative-frameworks.md)

## What It Helps You Do

- Find the main scientific story in a completed analysis project.
- Decide which results to feature, shorten, move to the supplement, or leave out.
- Draft full biomedical manuscripts from the evidence in a project folder.
- Find relevant papers for a research question, verify the citations, and extract study details with source support.
- Improve abstracts, titles, figure legends, table text, cover letters, and reviewer responses.
- Adapt a manuscript for a target journal or article type.
- Keep author notes and unresolved checks separate from text meant for submission.
- Audit a finished or half-finished project: reproduce it, check every number in the paper against the code, and fix what is wrong.
- Find the analytic choices a reviewer could call arbitrary, and make each one principled.
- Clean up analysis code so a collaborator can read and rerun it, using standard packages instead of hand-written helpers.

## Install

The skill works in Claude Code and Codex, and in any other agent that reads Agent Skills. The repository is called `biomedical-publication-skill`; the plugin and every install or update command use the name `biomedical-publication-suite`. One install gives you all four skills.

You can also paste this into Claude Code or Codex and let the agent do it:

```text
Install this plugin for all my agents, then teach me how to use it: https://github.com/caude1/biomedical-publication-skill
```

The agent will ask before running each install command. Expect a few approvals, because it downloads from GitHub and writes to your agents' settings folders.

### Claude Code

Inside Claude Code:

```text
/plugin marketplace add caude1/biomedical-publication-skill
/plugin install biomedical-publication-suite@biomedical-publication-suite
```

Or in a terminal:

```bash
claude plugin marketplace add caude1/biomedical-publication-skill
claude plugin install biomedical-publication-suite@biomedical-publication-suite
```

### Codex

```bash
codex plugin marketplace add caude1/biomedical-publication-skill
codex plugin add biomedical-publication-suite@biomedical-publication-suite
```

Start a new session or thread after installing so the agent loads the skills.

### Calling the skills

Agents usually pick the right skill from an ordinary request. To call one by name:

| Skill | Codex | Claude Code |
|---|---|---|
| Publication suite | `$biomedical-publication-suite` | `/biomedical-publication-suite:biomedical-publication-suite` |
| Senior investigator audit | `$senior-investigator-audit` | `/biomedical-publication-suite:senior-investigator-audit` |
| Readable scientific code | `$readable-scientific-code` | `/biomedical-publication-suite:readable-scientific-code` |
| Scientific exploration | `$scientific-exploration` | `/biomedical-publication-suite:scientific-exploration` |

After a folder install in Claude Code, the names are shorter: `/biomedical-publication-suite`, `/senior-investigator-audit`, `/readable-scientific-code`, and `/scientific-exploration`.

### Getting updates

- **Claude Code** can update the skill on its own. Type `/plugin`, open **Marketplaces**, select `biomedical-publication-suite` and choose **Enable auto-update**. Claude Code then checks for a new version shortly after each session starts and loads it the next time it starts. To update by hand instead, run `/plugin marketplace update biomedical-publication-suite`.
- **Codex** has no automatic option. Run this now and then; it updates the installed copy in place:

  ```bash
  codex plugin marketplace upgrade biomedical-publication-suite
  ```

- **Zip installs** do not update. Download the zip from the [latest release](https://github.com/caude1/biomedical-publication-skill/releases/latest) again and install or replace the skill folders.

Each release is listed on the [releases page](https://github.com/caude1/biomedical-publication-skill/releases) with a short note on what changed. About once a week, when you use one of the skills, it checks for a newer version and offers to update. After an update, the agent tells you what changed since the version you had and gives a short tutorial on using what is new. It sends nothing about you or your work; set `BPS_UPDATE_CHECK=off` to turn the weekly check off.

### Other agents

For Antigravity or its CLI, install the skill folders in `~/.gemini/config/skills/` for all projects or `.agents/skills/` within one project. [Antigravity skill locations](https://antigravity.google/docs/skills/)

For an agent without a plugin system, download `biomedical-publication-suite.zip` from the [latest release](https://github.com/caude1/biomedical-publication-skill/releases/latest) and unzip it into that agent's skills folder, for example `~/.gemini/skills/` for Gemini CLI. The zip holds the four skill folders. Gemini CLI can also install them directly once you are signed in to Gemini, one command per skill:

```bash
gemini skills install https://github.com/caude1/biomedical-publication-skill.git --path plugins/biomedical-publication-suite/skills/biomedical-publication-suite
```

```bash
gemini skills install https://github.com/caude1/biomedical-publication-skill.git --path plugins/biomedical-publication-suite/skills/senior-investigator-audit
```

```bash
gemini skills install https://github.com/caude1/biomedical-publication-skill.git --path plugins/biomedical-publication-suite/skills/readable-scientific-code
```

```bash
gemini skills install https://github.com/caude1/biomedical-publication-skill.git --path plugins/biomedical-publication-suite/skills/scientific-exploration
```

### Several agents on one computer

Install the plugin in Claude Code and in Codex, and use a skills folder only for the other agents. Do not also put the skills in `~/.agents/skills` or `~/.claude/skills`: Codex reads `~/.agents/skills` and Claude Code reads `~/.claude/skills`, so each would load the skills twice. A copy in one project's `.agents/skills/` folder is shared with everyone who works on that project.

In the Claude desktop or web app, upload the same zip as a skill in the Skills settings.

With git instead of the zip, clone once and copy or link the skill folders into the agent's skills folder:

```bash
git clone https://github.com/caude1/biomedical-publication-skill.git
```

```bash
cp -R biomedical-publication-skill/plugins/biomedical-publication-suite/skills/* ~/.gemini/skills/
```

Run `git pull` in the clone to update a linked copy; a copied folder is replaced the same way as a zip install.

### What is in the repository

Each skill is one folder under `plugins/biomedical-publication-suite/skills/`. The plugin wraps those folders with a short description file for each tool (`.claude-plugin/` and `.codex-plugin/`), and the repository lists it in a catalog that each tool reads (`.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json`). The instructions, figures and helper scripts are shared; the helpers need only Python 3.10 or later.

## Prompt Library

These prompts are written for the most common setup: the agent is already running inside the research directory that contains the analysis, results, figures, tables, notes, and drafts.

For the first line, use whichever handle fits how you installed it:

```text
Codex:                                $biomedical-publication-suite
Claude Code, plugin install:          /biomedical-publication-suite:biomedical-publication-suite
Claude Code, folder or zip install:   /biomedical-publication-suite
Any agent:                            Use Biomedical Publication Suite.
```

The agent also loads the skill on its own when a request matches what it does, so the handle is optional.

### 1. Propose The Manuscript Before Drafting

Use this when the project is messy, exploratory, high stakes, or still needs a narrative decision before anyone spends time on a full draft.

```text
$biomedical-publication-suite

Review this directory as a completed biomedical study and propose the manuscript before drafting it.

Run a narrative audit. Inventory the analysis, results, figures, tables, notes, and any existing draft. Return:

1. The proposed scientific story.
2. The headline finding and central manuscript thesis.
3. A one-line-per-section manuscript outline.
4. The editorial rationale for what you would feature, subordinate, move to supplement, cut, or reserve for limitations.
5. Open author-verification items for anything that cannot be confirmed from the project files.

Use your best judgment to decide what the paper is about.

Do not draft the full manuscript yet. I want to review the narrative first.
```

### 2. Build The Full Manuscript

Use this after you have approved a narrative audit, or when the project already has a clear manuscript direction.

```text
$biomedical-publication-suite

Build the full manuscript package from this directory.

If a narrative brief or narrative audit already exists, build from the approved narrative. Otherwise, treat this as a completed biomedical study: review the project evidence, decide the strongest manuscript narrative, and use your best judgment on what to feature, subordinate, move to supplement, cut, or reserve for limitations.

Infer the study design, article type, and target-journal needs from the project files when possible. If they are not clear, make conservative choices and record them as author-verification items rather than stopping.

Proceed without clarifying questions unless something is truly blocking. Do not invent missing numbers, methods, results, ethics language, citations, or journal requirements.
```

### 3. One-Shot Manuscript Draft

Use this when you want the agent to move directly from project folder to manuscript draft without a narrative checkpoint.

```text
$biomedical-publication-suite

Review this directory and produce a complete manuscript draft.

Use your best judgment to decide the manuscript narrative, including what to include, subordinate, move to supplement, cut, or reserve for limitations. Do not mechanically summarize every output. Organize the results into the strongest scientific story supported by the project files.

Draft the manuscript, reconcile every number and citation against the project outputs, review the prose by reading it against the skill's register guide, and list author-verification items separately.
```

### 4. Refine Existing Draft

Use this when a manuscript already exists but needs a stronger story, cleaner structure, or publication-facing prose.

```text
$biomedical-publication-suite

Review this directory and revise the existing manuscript draft.

Use the project outputs to judge whether the current draft has the right narrative, whether sections should be cut, reordered, or reframed, whether any included result distracts from the central thesis, and whether any omitted result should be restored.

Revise the manuscript directly. Keep author-facing notes separate from the manuscript.
```

### 5. Skeptical Pre-Draft Critique

Use this when you are not sure the project supports a manuscript yet, or when you want a hard editorial read before drafting.

```text
$biomedical-publication-suite

Review this directory as a skeptical senior reviewer.

Do not rewrite yet. Tell me:

1. What paper this project is currently trying to be.
2. Whether the central claim is earned.
3. Which results belong in the main text.
4. Which results belong in the supplement.
5. Which results should be cut or kept only as internal context.
6. What must be fixed before drafting.
7. Whether there is a publishable manuscript here, and if so, what the best version is.
```

### 6. Journal Adaptation

Use this when you have a draft and need it reshaped for a specific journal or article type.

```text
$biomedical-publication-suite

Adapt the manuscript package in this directory for the target journal and article type named in the project files.

If the target journal or article type is not specified, infer the most appropriate format conservatively and record the assumption as an author-verification item.

Match the journal's structure, abstract format, length expectations, reporting-guideline needs, references, display limits, and required statements where available. Preserve the central thesis and scientific accuracy.
```

### 7. Reviewer Response

Use this when editor or reviewer comments are available as files in the directory or pasted into the chat.

```text
$biomedical-publication-suite

Use the reviewer and editor comments in this directory, or the comments pasted below, to revise the manuscript and draft a point-by-point response.

For each comment:

1. Classify the issue.
2. Decide whether to revise, clarify, add analysis, decline, or explain.
3. Make the manuscript change when warranted.
4. Draft response text naming what changed and where.
5. If you would push back, do so respectfully and explain the reasoning.

Keep manuscript revisions separate from response-letter explanations.
```

### 8. Find And Extract The Literature

Use this when you want the agent to build a reliable evidence base before writing, revising, or answering reviewers.

```text
$biomedical-publication-suite

Find the relevant biomedical literature for this question and build a verified evidence package.

First define the question and inclusion criteria. Then search broadly across available literature sources, reference lists, citation trails, registries, and full text when available.

Do not trust a paper just because a search result or web page mentions it. Verify each citation before using it. For every included study, extract the key details with a source locator or quote whenever possible.

Return:

1. The search strategy.
2. The candidate papers found.
3. The included and excluded studies with reasons.
4. The verified citations.
5. The extracted study details.
6. Any papers or fields that still need full-text access or author review.
```

When the draft already exists, try: “Audit this manuscript and supplement against the supplied sources. Show me the consequential discrepancies, the source locations, and which parts you could check.” The [manuscript evidence audit](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/manuscript-evidence-audit.md) follows each citation use and material uncited claim in the deliverable.

### 9. Cut To A Word Limit

Use this when the draft is over the journal's limit.

```text
$biomedical-publication-suite

Bring the main text under the journal's word limit.

Reorganize and rewrite overlapping paragraphs before trimming sentences in place, so the argument still flows. Keep every number, citation and claim, or tell me what you removed. Report the final count and how it was counted.
```

### 10. Fix A Sentence Or Paragraph

Use this when a passage sounds informal, convoluted, overconfident or AI-written.

```text
$biomedical-publication-suite

I don't like this passage: "<paste it here>"

Tell me what is wrong with it, then give me two or three distinct rewrites in a plain, formal scientific register and say which you prefer. Do not change any number or claim.
```

### 11. Prune The Supplement

Use this when the supplement has grown into an archive.

```text
$biomedical-publication-suite

Rethink the supplementary materials from the paper's central claim outward.

Keep what a reader needs to evaluate or reproduce the main findings, plus anything the reporting guideline or venue requires. List what you would leave out and could add back if a reviewer asks.
```

### 12. Cold Reads Before Handoff

Use this when a manuscript, figure or response letter is nearly final.

```text
$biomedical-publication-suite

This manuscript and its figures are nearly final. Run cold reads with fresh readers who know nothing about the project, from at least three perspectives.

Fix what they misread, adopt the suggestions that make the paper clearer or more correct, and decline the ones that would only add length or hedging. Then have new readers check the revised version. Tell me what changed and what you declined.
```

### 13. Publication-Ready Figure

Use this when a figure needs to look like it belongs in a major journal.

```text
$biomedical-publication-suite

Redraw Figure 2 from the analysis outputs so it would look at home in JAMA or NEJM.

Start from the house style and use your judgment about which parts fit this figure. Keep each group's color and marker consistent with the other figures. Export it at print width, look at the export yourself, and have a figure-first cold reader tell you what they think it shows.
```

### 14. Make It Easy For A First-Time Reader

Use this when a draft is accurate but hard to follow, especially a methods-heavy paper written for clinicians.

```text
$biomedical-publication-suite

Read this manuscript as a clinician who has never seen the project. Mark every place where that reader would stop to ask what something means, why we did it, or what a phrase refers to, and every number or rule that could look arbitrary.

Repair the earliest misleading phrase. Explain consequential choices from the study record, remove defenses left over from drafting, and keep any restriction the reader needs to interpret the result. Preserve required methods and report substantive changes.
```

### 15. Audit A Research Project

Use this when a project needs a senior look: an analysis built by earlier agents, a paper headed for resubmission, or results you no longer trust.

```text
$senior-investigator-audit

Audit the project in this folder as its senior investigator. Reproduce the analysis, check every number in the manuscript against the code, fix what is wrong in your working copy, and judge each analytic choice, including any that a reviewer could call arbitrary.

Run only the few new analyses that would change the paper. Then show me the updated narrative, what you found and fixed, and your recommendations, and change nothing in the project until I approve.
```

### 16. Readable Analysis Code

Use this when code works but is hard to follow, or before you share it.

```text
$readable-scientific-code

Simplify this analysis so a collaborator can follow and rerun it. Use standard packages instead of hand-written helpers, keep every choice that defines the analysis, and show me that the results are unchanged.
```

### Recommended Defaults

Use **Prompt 1** when the project is messy, exploratory, or high stakes. That is the best main workflow.

Use **Prompt 2** after you approve the narrative.

Use **Prompt 3** when you want the agent to produce the paper without a checkpoint.

Use **Prompt 5** when you are not sure the project actually supports a manuscript yet.

Use **Prompt 8** when the manuscript needs a stronger literature base, when you are starting a review-style task, or when you want citation and study extraction checks before drafting.

Use **Prompt 12** before sending a draft to coauthors or a journal.

Use **Prompt 15** when the analysis itself needs checking before the writing does.

## What Makes It Different

Many manuscript-writing prompts produce a project memo: a chronological summary of files, decisions, caveats, and disconnected results. Biomedical Publication Suite pushes the agent toward the finished paper instead. It asks the agent to write for the reader of the manuscript, not for the person managing the project.

The skill emphasizes:

- the final scientific logic, not the research timeline;
- prose that gives first-time readers the basis for consequential choices and the information needed to interpret each finding,
- an audit that verifies the analysis before polishing the paper, and changes nothing until you approve;
- established packages and libraries rather than hand-written replacements;
- the strongest accurate finding, not every available output;
- broad literature discovery followed by citation verification;
- study details extracted from sources, not memory;
- confident language inside the evidence boundary;
- limitations in the right place, not defensive hedging throughout the manuscript;
- a plain, formal register that is neither performed, loose nor convoluted;
- prose reviewed by reading, with scripts kept to facts a machine can settle;
- a lean limitations section and a short, selective supplement;
- cold reads by fresh readers before a near-final draft or figure is handed over;
- figures drawn to a restrained, journal-quality default;
- clean publication text first, with author checks kept separate.

## Figure generation

Try “Design a figure that shows when the groups separated and how uncertain the difference is. Make it work at the journal's print width.”

For open design decisions, the suite can [look for published examples](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/scientific-figure-conception.md), including the CNS Paper Figure Gallery. It checks the artwork and caption, builds an original figure from study outputs, and compares alternatives when the scientific reading could change. [Optional tools](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/tool-contracts.md#find-published-figures) search gallery metadata and render color and grayscale print proofs locally from PDFs.

### One study at two widths

In this synthetic example the full-width figure aligns the program period, numbers assessed, group means and between-group differences. The [one-column version](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/assets/recovery-compact.pdf) concentrates on the difference. Both come from the same [R script](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/assets/recovery-example.R) and [synthetic estimates](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/assets/recovery-example.csv).

![Synthetic knee rehabilitation trial with a primary difference of 36 metres at week 12 and a less precise difference of 10 metres at week 24](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/assets/recovery-example.png)

Explore the [full-width PDF](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/assets/recovery-example.pdf), [assay matrix with individual follow-up](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/assets/patient-example.png), [time to booking and attendance](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/assets/figure-example.png) and [subgroup forest plot](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/assets/forest-example.png). [All five designs with data and source](plugins/biomedical-publication-suite/skills/biomedical-publication-suite/references/figure-house-style.md#runnable-designs)

[What we tested](plugins/biomedical-publication-suite/tests/figure-generation-pilot.md)

## Repository Layout

    plugins/biomedical-publication-suite/

The full plugin package.

    plugins/biomedical-publication-suite/skills/biomedical-publication-suite/

The portable Agent Skill. This is the folder to copy or link for agents that support skills directly.

    .agents/plugins/marketplace.json

The plugin catalog that Codex reads.

    .claude-plugin/marketplace.json

The plugin catalog that Claude Code reads.

    .github/workflows/tests.yml

Runs the helper unit tests and the package integrity check on every push.

    .github/workflows/release.yml

Publishes a release with the zip whenever a new version reaches `main`.

Version history is in [CHANGELOG.md](plugins/biomedical-publication-suite/CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE). Sources that informed the design keep their own licenses and are credited in the [third-party notices](plugins/biomedical-publication-suite/THIRD_PARTY_NOTICES.md).
