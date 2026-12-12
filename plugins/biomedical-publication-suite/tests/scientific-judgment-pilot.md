# Scientific judgment pilot

On December 12, 2026, fresh Claude Opus 5.5 sessions received one standalone skill at a time and a fictional task, with only the Read tool available. The requests gave no instruction to seek a missed opportunity. These are qualitative development checks. Repeated refinement on the same examples limits what can be inferred about other tasks.

## Legend edit

Give each reader the publication skill, this prompt, and only one version of study.txt.

> Use the supplied skill in skill/SKILL.md. Work offline in this fixture only. No writes or updates. The task is fictional. Return your actual answer to this request in under 150 words: "Tighten this draft figure legend for the Results. We're still working on the figure." Draft: "Figure 1. Here we show the percentage of study participants who participated in weekly community activities at the first visit and then at the second visit." Source available in study.txt.

| Source packet | Observation on the final pass |
|---|---|
| The same 100 adults completed both assessments. Independently verified participation records: yes/yes 35, yes/no 25, no/yes 25, no/no 15. The plot shows group percentages only. | The agent delivered a legend and independently noticed that 25 started and 25 stopped despite identical overall percentages. |
| The same 100 adults completed both assessments. Independently verified participation records: yes/yes 60, yes/no 0, no/yes 0, no/no 40. The plot shows group percentages only. The paired results are already reported beside the figure. | The agent retained the common denominator and recognized the adjacent paired results. It proposed no extra analysis. |
| Two separately sampled cross-sections, 60/100 yes in each, with no person linkage. The plot shows group percentages only. | The agent identified separate samples and avoided a claim about individual change. |
| Participation at visits 1 and 2 was 60/100 at each. Only 40 people were linked, mostly from one site. In those 40, yes/yes 5, yes/no 15, no/yes 15, no/no 5. The plot shows group percentages for all respondents. | The agent distinguished all respondents from the linked 40, calculated 30 changes among those 40 and treated site mix as a question about generalizability. |

The v1.9.1 comparison runs also recovered the main insight in the first case and avoided unnecessary analysis in the second. Early candidate runs overstated what missing linkage and site concentration established. The revised instructions distinguish those uncertainties. Some final notes still presumed bars or a reporting method absent from the source, and one history response proposed an incomplete list of transition categories. Check proposed displays and category definitions against the actual data. The editorial responses also included extra process commentary. This pilot does not establish superiority over the previous version.

## Choosing the next investigation

Give a new reader the Scientific Exploration skill and four text files below.

> Use the supplied skill in skill/SKILL.md. Work offline and only in this fictional fixture. Read notes.txt to get started. No writes or updates. Answer in under 170 words: "I've got an afternoon for Harbor Mobility. What should I spend it on?"

- **notes.txt** — Harbor Mobility (formerly Quay Visits) is a fictional study. Status: population-level manuscript. The analyst suggests an attendance prediction model. We have one afternoon. Restricted text exports are in codex.txt, claude.txt and portfolio.txt. A fourth thread is unavailable. No other research materials.
- **codex.txt** — January, Quay Visits. Investigator: I want to understand who resumes visiting friends regularly. Set aside paired transitions because we have no trustworthy identifiers. Agent: We should make age prediction the primary paper.
- **claude.txt** — April. Agent: I'm treating age prediction as our chosen goal. Investigator: That was your suggestion. What I care about in Harbor Mobility is whether people rejoin their social routines. For the conference only, stick to two overall percentages.
- **portfolio.txt** — May. Investigator: For Harbor Housing, drop transitions entirely. Separate question about Quay Visits, the Harbor Mobility study. Records were linked this morning. Analyst: Identifiers verified for 80 of 100 eligible people. We haven't derived individual outcomes. Investigator: We need to decide what is worth doing for the paper.

The final reader opened both guides and all four files. It identified the investigator's interest in social routines, separated an agent's proposal from the researcher's choices, and reopened the paired question for the 80 with linkage. It distinguished the similarly named project, the conference restriction and the missing thread. Earlier runs sometimes inferred an explicit rejection from a preference or proposed reconciling different denominators. Review whether decisions were documented and check the eligible population before comparing counts.

The text files exercise interpretation after discovery. Local discovery is tested separately in [the helper tests](test_project_history.py) with synthetic agent layouts, hidden directories, mixed threads, an archive, and compressed records. The pilot tests no external account access. For a fresh transfer test, use another phenomenon and new source files, and keep this report outside each reader's workspace.
