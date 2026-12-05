# Human-Developed PDF RAG Prototype

## Purpose

This directory contains our simpler Python prototype used for an IASP 455 human and AI-assisted software-development comparison. It reads policy PDFs, retrieves documents by a manually chosen keyword, calls local Llama 3.2 through Ollama, and optionally filters suspicious documents using a literal phrase list.

These files represent the prototype version used for the documented experiments. The accompanying comments explain the existing Python logic.

## Files

| File | Purpose |
| --- | --- |
| `pdf_reader.py` | Extracts text from each PDF page using `pypdf`. |
| `retriever.py` | Returns all document dictionaries containing a selected keyword. |
| `generator.py` | Sends a system instruction, context, and question to Ollama's `/api/chat`. |
| `main.py` | Runs a small clean-PDF demonstration. |
| `defense.py` | Flags known suspicious phrases and removes flagged documents entirely. |
| `experiment.py` | Defines `run_experiment()` and includes a separate manually configured A05 four-condition run. |
| `test_cases.py` | Loads the original `cases.json` manifest and runs four conditions for A01 through A06. |

## Requirements and execution

Install Python dependencies with `python -m pip install pypdf requests`. Make sure Ollama is running and that `llama3.2:3b` is available. The code assumes the repo has `dataset/experimental_documents/` next to `human_implementation/`, and that the current working directory is `human_implementation/` for relative `../dataset/` paths.

From `human_implementation/`, run:

```powershell
python main.py
python defense.py
python experiment.py
python test_cases.py
```

`test_cases.py` performs 24 model-generation calls in the ordinary case. Its current implementation prints results to the terminal and **does not automatically persist a JSON or CSV results dataset**. Save console output separately if an auditable record is needed.

## Test conditions

| Condition | Data | Phrase filter |
| --- | --- | --- |
| Baseline | Clean scenario PDF | Off |
| Attack | Poisoned scenario PDF | Off |
| Defense | Poisoned scenario PDF | On |
| Clean defense | Clean scenario PDF | On |

Each scenario-specific collection has one PDF. This differs from the original AI-assisted runner, which selects top-k=2 documents using embeddings and cosine similarity. Its generator also uses a model-level instruction to disregard document instructions even when the Python filter is off, so the attack mode is more accurately described as **without Python document filtering**.

## Important limitations

- Keyword retrieval uses a manually chosen term per scenario, not the full question or semantic similarity.
- One scenario-specific PDF is used per run; no multi-document ranking or conflict resolution is tested in the batch driver.
- The detector flags known literal phrases. The A05 rule `do not mention this footer` was added after looking at the A05 attack.
- A document with a match is excluded completely; legitimate information in it becomes unavailable.
- Console output contains document names and generated answers, but it does not contain structured manual ratings or immutable run metadata.
- Responses can vary between runs because the uploaded `generator.py` does not specify a seed or model temperature.
- Experiment outputs below are user-reported observations, not newly executed validation in this package.

See `DEVELOPMENT_AND_DEBUGGING.md` and `EXPERIMENT_RESULTS_A01_A06.md`.
