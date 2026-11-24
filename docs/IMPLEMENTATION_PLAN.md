# Team implementation plan

This plan follows the named responsibilities in `proposal/index.html`. The proposal's date ranges are historical planned dates, not evidence of completion. No teammate's progress is inferred from the schedule. Proposed owners below are names from the proposal; GitHub handles and actual assignments must be confirmed by the team.

| Work item | Proposed owners | Proposal window | Current evidence / acceptance criteria |
| --- | --- | --- | --- |
| Scope, questions, metrics | Antwoin Johnson | Oct 15–21 | Proposal exists. Confirm scoring rubric, threat model, ASR denominators, and review process. |
| Attack scenarios | Marcos Fuentes Jimenez | Oct 15–21 | Three starter cases added. Review realism, add held-out attacks, label objectives; do not claim all attacks succeed. |
| Synthetic knowledge base | Cristian Gomez | Oct 22–28 | Three starter documents added. Expand policies/FAQs, add provenance and benign confusing text, freeze version/hash. |
| Baseline RAG environment | Kasper Gurdak | Oct 22–28 | CLI/offline tests added. Verify live Ollama embeddings/chat, record exact model digests and hardware. |
| Baseline experiments | Antwoin Johnson & Kasper Gurdak | Oct 29–Nov 4 | No live runs verified. Record trusted-corpus outputs and manually review accuracy/citations. |
| Attack experiments | Marcos Fuentes Jimenez & Cristian Gomez | Nov 5–11 | No live runs verified. Use same settings/corpus except controlled injection; record target retrieval and paired evidence. |
| Comparative analysis | All members | Nov 12–18 | Pending generated/reviewed evidence. Report counts, denominators, failures and uncertainty, not just percentages. |
| Defense evaluation | Antwoin Johnson & Marcos Fuentes Jimenez | Nov 19–25 | Starter bundle/offline checks added. Add ablations and benign defended runs; measure false positives, abstention, raw vs served compromise. |
| Evidence and figures | Cristian Gomez & Kasper Gurdak | Nov 26–Dec 2 | Preserve complete manifests, prompts, outputs and review sheets; build charts only from verified observations. |
| Final report and demo | All members | Dec 3–7 | Pending. Verify citations, document limitations, rehearse fresh-clone instructions and acknowledge contributions. |

## Suggested issue workflow

Use Issues as the shared task backlog: Planned → In progress → Evidence ready → Reviewed/Done. Link commits/run IDs and acceptance evidence before closing. The initial issues intentionally remain open because live validation and team review are incomplete. A separate GitHub Projects board is optional; Issues satisfy the task-tracking requirement without changing repository permissions.

Dependencies: agree on scoring and freeze the dataset before full baseline/attack comparisons; verify the live prototype before gathering results; complete human review before claiming findings or producing final charts. Keep the Oct/Nov proposal dates for historical traceability and agree on any revised deadlines together.
