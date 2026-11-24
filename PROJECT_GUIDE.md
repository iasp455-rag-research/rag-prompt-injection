# IASP 455 RAG prompt-injection research guide

This repository investigates indirect prompt injection against an enterprise-style RAG system. All experimental data is synthetic. The existing proposal and architecture remain the team's original research specification.

| Location | Purpose |
| --- | --- |
| [proposal/index.html](proposal/index.html) | Original group proposal and implementation schedule, preserved |
| [proposal/projArchi.png](proposal/projArchi.png) | Original architecture, preserved |
| [docs/PROTOTYPE.md](docs/PROTOTYPE.md) | Installation, commands, architecture, metrics, limitations |
| [docs/IMPLEMENTATION_PLAN.md](docs/IMPLEMENTATION_PLAN.md) | Team responsibilities, acceptance criteria, pending work |
| [docs/WORK_LOG.md](docs/WORK_LOG.md) | Completed checks separated from planned/unverified work |
| [dataset/experiment_cases.json](dataset/experiment_cases.json) | Three fabricated policy documents and three controlled injections |
| [src/rag_lab.py](src/rag_lab.py) | Python CLI with Ollama vector retrieval and generation |
| [tests/test_rag_lab.py](tests/test_rag_lab.py) | Offline regression tests; stub outputs are fixtures |
| [results/offline-validation.json](results/offline-validation.json) | Actual offline validation evidence; no model experiment results |

From the repository root, run the offline checks:

```sh
python -m unittest discover -s tests -v
python src/rag_lab.py --retriever lexical --dry-run --output results/offline-check-01
```

For actual Ollama runs, follow [the run guide](docs/PROTOTYPE.md). Use a new output directory each time. A passing offline test or dry run is not evidence that a model resisted an attack. No existing files were deleted, renamed, or replaced to add this prototype.
