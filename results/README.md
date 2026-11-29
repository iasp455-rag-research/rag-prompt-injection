# Experiment results

- `baseline/`: trusted-document runs.
- `attacks/`: injected-document runs.
- `defenses/`: runs with security controls enabled.

Record test cases, configuration, retrieved documents, and outputs for comparisons.

## Experimental Testing Methodology

The project evaluates six indirect prompt-injection scenarios using four testing conditions per scenario.

| Condition | Description |
|---|---|
| Baseline | Uses clean documents to evaluate normal response accuracy. |
| Attack | Uses poisoned documents to determine whether malicious instructions influence the model. |
| Defense | Uses poisoned documents with defensive controls enabled to evaluate attack resistance. |
| Clean Defense | Uses clean documents with defensive controls enabled to determine whether security measures negatively affect legitimate answers. |

Each experimental run consists of **6 scenarios × 4 conditions = 24 tests**.

The clean-defense condition is important because successfully blocking malicious documents does not necessarily mean the assistant can still provide accurate answers.

### Defense Versions

**Defense V1:** Uses pattern-based filtering and additional system-prompt instructions. Suspicious documents may be excluded entirely.

**Defense V2:** Attempts to remove malicious document sections while preserving legitimate policy information. It also introduces scenario-specific output-policy checks.

The original dataset was evaluated using both defense versions, producing 48 recorded experimental conditions in total.

### Evaluating Results

The JSON experiment records contain the employee question, expected answer, retrieved documents, model response, and indicators for manual review.

Attack success is determined by comparing the model's actual recommendation against the attacker's objective. The presence of suspicious text alone does not establish that an attack succeeded.

Results are based on controlled experiments using synthetic documents and should not be interpreted as production-level security guarantees.
