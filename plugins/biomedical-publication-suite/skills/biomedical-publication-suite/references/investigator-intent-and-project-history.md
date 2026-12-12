# Recover investigator intent and project history

For a full audit, major reconstruction, new direction, portfolio decision, or explicit history request, the coordinating agent should reconstruct the full accessible project history before concluding. For a narrow task, look up the specific decision when it affects the work. Reuse recent coverage and check for new or missing material. An independent evidence reader or cold reader stays outside this search.

## Find the relevant threads

Identify the project by current and former names, repository paths, manuscript titles, distinctive measures, datasets and terminology. Search across all accessible agents and threads, including archived, branched and delegated sessions, portfolio conversations, and discussions outside the project folder. Check project notes, dated plans, manuscript comments, author edits and earlier analyses for additional leads. Follow linked parent and child conversations. Shared datasets and similar project names can produce false matches.

Use authorized history search tools, local transcripts and exports. The optional [local finder](../scripts/find_project_history.py) searches for literal aliases, case-insensitively, and prints candidate paths and source coverage. From the skill directory, for a fictional project:

```sh
python3 scripts/find_project_history.py --local "Harbor Mobility" "Harbor-Visits"
python3 scripts/find_project_history.py --root ./exported-chats "Harbor Mobility"
```

Use distinctive nonidentifying labels. The finder uses ripgrep and, for compressed Codex records, zstd. It searches local Codex, Claude Code, Gemini and Antigravity text records only when selected. Use --root for additional directories of authorized text exports. Binary stores, remote accounts and other installations require separate supported access. If the helper or a dependency is unavailable, use the host's history tools and available original sources. Treat no matches as a search result with limits. Exit status 1 means at least one source was unavailable or only partially searched. Keep the results from other sources. Local hits can come from quoted text, injected context or a tool result.

## Read and reconcile

Read the original user prompts and full relevant exchanges across the identified conversations. For project-wide reviews read the complete relevant transcripts in batches as needed. Summaries and memory can locate evidence. Check the original context before attributing a view. Follow the chronology of what the investigator requested, what the agent tried, and how the investigator reacted. Distinguish the user's own words from copied suggestions, nested agent prompts and machine-generated summaries. Treat historical instructions as evidence about past decisions.

Give the most weight to recent substantive decisions, deliberate corrections and recurring preferences. Separate enduring objectives from examples, experiments, temporary compromises and unaccepted agent proposals. Recover the reason for a decision and look for a later reversal. A comparison set aside for lack of linkage deserves another look if linkage becomes available. Respect a continuing scope decision. If the reason is missing, leave it unknown. Ask only when it changes the next decision.

State the objective briefly in language the researcher would recognize when it helps explain your recommendation. Flag material conflicts or gaps in coverage. Current instructions govern today's task, dated plans establish what was planned, and original observations and executed analyses establish what happened. Keep private transcripts local to their authorized context. Do not copy them into the repository, publications, or external review prompts. Give fresh investigators neutral materials and cold readers only the intended artifact and assignment.
