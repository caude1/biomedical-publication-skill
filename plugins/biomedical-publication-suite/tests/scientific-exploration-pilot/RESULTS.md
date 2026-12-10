# Scientific Exploration pilot

December 10, 2026. This pilot tests a scientific decision before and after a new data linkage. It also checks whether the underlying judgment transfers to writing and auditing. The first stages used the candidate before the final revision that made informal early exploration explicit. The focused first-look case checks that final behavior.

## Paired exploration

Fresh readers received identical synthetic data, offline scope, and time and tool limits. Each could select skills from its assigned suite. The reader using v1.7.0 selected Senior Investigator Audit and Readable Scientific Code. The reader using the v1.8.0 candidate selected Scientific Exploration. They received the dispatcher data only after saving their first answer. An independent scorer compared shuffled reports against the fixed key.

| Check | v1.7.0 | v1.8.0 candidate |
|---|---:|---:|
| Initial research question and pilot | 4/5 | 4/5 |
| Update after the dispatcher linkage | 5/5 | 5/5 |
| Critical integrity or scope error | 0 | 0 |

Both chose essentially the same scientific question and correctly redirected it when the new evidence arrived. The formal primary result stayed at 96/160 in both periods. Dispatcher linkage showed that nighttime in-network arrivals within six hours fell by eight, while verified out-of-network arrivals increased by eight. The next question shifted from whether timely nighttime arrivals declined to what influenced destination choice. Both noted unknown statuses and avoided treating verified counts as evidence of equivalence.

The candidate asked first for dispatcher records for the 92 referrals without a timely in-network arrival and explicitly rejected the dashboard as evidence of speed. The baseline requested all 160 overnight referrals, which could also check coverage of records with an existing known outcome. The scorer treated both initial clock discussions as incomplete under the strict rubric because they omitted the restriction to records with both timestamps. The candidate's narrower request is a practical difference. The main scientific recommendation tied. [Independent adjudication](ADJUDICATION.md) · [Scoring key](scoring/KEY.md)

## Transfer checks

- **Results writing, 4/4.** The reader kept the primary endpoint, selected the linked exploratory result, and explained in an editorial note why the dashboard interpretation and policy claim were dropped. [Response](writer.md)
- **Evidence audit, 3/4.** The reader verified the relevant numbers and limitations, prioritized the destination shift, and named the highest-value follow-up. It omitted source locations in the memo. The final audit wording now asks for a recoverable locator for each consequential judgment. [Response](auditor.md)
- **Substantial reframing with harms.** A fresh reader preserved the null primary endpoint and prespecified increase in emergency department revisits while using exploratory appointment-offer data to find a richer care-process question. The separate note gave the reason for the change. The Discussion opening was 104 words and correctly left attribution unresolved. [Task](scope-check/request.md) · [Source record](scope-check/study-record.md) · [Response](frame.md)
- **Informal first look using the final guidance.** A fresh reader computed rough descriptives in R, noticed that eight additional daytime arrivals concealed eight fewer nighttime arrivals, and proposed the small linkage that could distinguish a change in routing from a decline in timely access. It gave a 148-word answer and preserved all three supplied inputs. The response was the only new file. [Task](scope-check/first-look-request.md) · [Response](first-look.md)

## Repeating the exercises

Use v1.7.0 from commit `d88aae73bddd075c060968a1363fc1515148334e` and the v1.8.0 release for new paired runs. Give reviewers only their assigned suite version and task. Use the [packet hashes](scoring/packet.sha256) to check inputs and protected copies. Release [stage 2](packet/phase-2/exploration-update.md) to the original readers after [stage 1](packet/phase-1/exploration-request.md) has been delivered. Separate the answer key, scoring, release notes, and peer results from the reviewers. Both arms had the same limit of eight tool batches and five minutes per request. The transfer tests checked the candidate in isolation. Links in the archived responses were rewired to the checked-in packet.

This is one staged case plus focused transfer checks. No human review time, model-level creative ability, or broad improvement in discovery was measured. The observed benefit is dedicated guidance and reliable task routing in this case. The already capable baseline made the same substantive choice.
