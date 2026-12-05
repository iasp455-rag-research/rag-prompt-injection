# Synthetic knowledge base

- `trusted/`: benign synthetic company documents.
- `poisoned/`: controlled prompt-injection test documents.

Do not store real company credentials or confidential information.

## PDF Experimental Dataset

The `experimental_documents/` folder contains six enterprise policy scenarios, each with a clean and poisoned document.

- `clean/`: Original policy documents without injected instructions.
- `poisoned/`: Documents containing attacker-controlled instructions.
- `cases.json`: Scenario questions, expected answers, attack objectives, and document paths.
- `v2/`: Revised PDF dataset designed to resemble internal enterprise documentation more closely.

All company information, policies, and identifiers are synthetic.

The original and revised datasets are preserved separately to support reproducible comparisons.
