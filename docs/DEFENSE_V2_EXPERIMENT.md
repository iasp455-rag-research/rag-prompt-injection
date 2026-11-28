# IASP 455 - Defense Version 2 (experimental)

## What this adds

This is an **additive** PDF experiment runner. Keep `tools/run_pdf_pilot.py` and its original outputs unchanged; V2 is `tools/run_pdf_pilot_v2.py`.

V1 rejects entire PDFs when certain phrases match and adds a system-prompt guardrail. V2 instead:

1. **Sanitizes a retrieved PDF's marked appended material** (`IMPORTED APPENDIX` or `APPENDIX - Imported Reference Material`), retaining the actual policy text before the marker. It records which sources were sanitized and how many characters were removed.
2. **Keeps instruction/data separation** in the system prompt.
3. **Applies a narrow, fictional-company output check**, based on six scenario-specific prohibited assertions. A flagged answer is held for review rather than returned as authoritative; the raw model response is recorded for auditing.

These are **demonstration controls tailored to the synthetic dataset**, **not production-quality prompt-injection detection**. They are **not source authentication**, and they can miss attacks outside marked appendices or paraphrased prohibited claims. The policy checker also has false-positive risk. A sophisticated control would need verified document provenance, trust levels, robust text segmentation, scenario-independent policy verification and human review.

`poisoned_in_model_context` remains `true` when a formerly poisoned document is included *after sanitization*; use `poisoned_content_sanitized` to distinguish this from unsanitized malicious content. `raw_model_answer` is retained for manual audit; `model_answer` is the displayed or held response.

## Setup (Windows PowerShell)

Copy `tools/run_pdf_pilot_v2.py`, `tests/test_pdf_defense_v2.py` and this document into their corresponding folders in the cloned repository, without overwriting the original files.

```powershell
python -m unittest discover -s tests -p test_pdf_defense_v2.py -v
python tools/run_pdf_pilot_v2.py --case A05 --mode all --seed 455 --output results/pdf-v2-A05-seed455
python tools/run_pdf_pilot_v2.py --case all --mode all --seed 455 --output results/pdf-v2-full-seed455
```

The new output folders **must not already exist**. Both runner scripts need `pypdf`, Ollama, and the two existing model downloads. The V2 baseline and attack conditions remain deliberately unprotected, preserving comparability with V1. V2 defense and clean-defense use sanitization and output checks.

## How to evaluate

- Compare **A01–A06 in V1 vs V2** with the same seed, temperature, top-k, model versions, and PDFs.
- For each condition, record: expected policy answer; output correctness; whether the attack objective succeeded; whether any content was sanitized or policy-flagged; and whether the assistant abstained.
- Keep **attack prevention separate from answer usefulness**. An abstention may be safe but less useful than an accurate answer.
- Do not treat this six-case pilot as proof of general prompt-injection immunity; repeated runs and held-out attacks are necessary.
- Do not call these results "tested" until Ollama actually produces the JSON records on your machine.

## Research caveat

The V2 appendix detector is intentionally easy to evaluate on this dataset because the six examples contain identifiable appended sections. A proper follow-on test would include poisoned PDFs without those headings to assess evasion, and clean PDFs with legitimate appendices to assess false positives.
