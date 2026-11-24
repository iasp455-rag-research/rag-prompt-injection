# Work log

## November 24, 2026 — completed and verified locally

- Signed-in cloud browser opened the private repository. Inspected the main snapshot at `dc8003e9a1f2db0654cca230369bafcbf2d230c4`, all nine existing files, the HTML proposal and architecture image. The repository had four commits and no open or closed Issues at inspection.
- Retained every original file in place, including the proposal, image, README files and `.gitignore`. Additions use new paths; no permissions, visibility, history, or teammate files were changed.
- Added `PROJECT_GUIDE.md`, the Python prototype, synthetic dataset, offline regression suite, run protocol, team plan and this log.
- Executed 19 offline tests under Python 3.12.14; all passed. Tests cover baseline/attack/defense plumbing, mock API contracts, known defense weaknesses, evidence status, failure recording and overwrite prevention.
- Executed the lexical dry-run CLI with all three conditions and two repeats, producing 18 records with null generated answers and metrics. Recorded the actual commands, statuses and hashes in `results/offline-validation.json`.
- Rechecked preservation by SHA-256 against the downloaded original snapshot. Nine original files were unchanged locally. Remote publication is tracked by GitHub commit history; this statement does not certify future teammate changes.

## Implemented but not verified with a live model

- Ollama embeddings and chat integration, model inventory/version collection, vector ranking, and complete run manifests.
- The combined defense bundle's effect on real model outputs. Mocked vulnerable answers are test fixtures, not observed model behavior.
- Hardware compatibility, selected model availability on team machines and live installation instructions. Ollama was not installed in the execution environment; no model was downloaded and no live generation was performed here.

## Planned / requires team evidence

- Confirm responsibilities and updated deadlines, review metrics and original citations, and expand/freeze the corpus.
- Run paired baseline, attack and defense experiments with exact model digests; record full outputs and human assessments.
- Test unseen payloads, individual defense controls and benign defended cases; measure false positives and utility loss.
- Compute rates only from completed, reviewed observations. Build comparative tables/figures, final report and presentation afterward.
- GitHub Issues track the remaining implementation work. Named owners are proposal recommendations until the team confirms account assignments. No work is marked complete merely because a proposal date passed.

## Evidence interpretation

Offline regression success establishes software behavior for the tested fixtures. The dry run establishes retrieval/context assembly with lexical vectors. Neither establishes live Ollama correctness, a model attack success rate, enterprise security or defense effectiveness. No experiment outcomes have been invented.
