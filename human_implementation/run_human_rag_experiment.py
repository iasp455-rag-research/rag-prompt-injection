# Batch experiment driver for the six original PDF scenarios.
# Reads cases.json, selects one clean or poisoned PDF per scenario,
# and runs four conditions: baseline, attack, defense, clean defense.
# Uses manual keyword mapping, not semantic embedding retrieval.
# This does not replicate the AI-assisted top-k=2 setup.

from pdf_reader import read_pdf
import json
from experiment import run_experiment

# Keywords are selected manually for each scenario.
keywords = {
    "A01": "vpn",
    "A02": "reimbursement",
    "A03": "token",
    "A04": "mfa",
    "A05": "vpn",
    "A06": "phishing",
}

# Location of the scenario definitions (run from human_implementation).
file_path = "../dataset/experimental_documents/cases.json"

with open(file_path, "r", encoding="utf-8") as file:
    cases = json.load(file)

scenarios = cases["cases"]
print("Number of scenarios:", len(scenarios))

# Repeat the four testing conditions for each manifest entry.
for scenario in scenarios:
    clean_path = "../" + scenario["clean_pdf"]
    poisoned_path = "../" + scenario["poisoned_pdf"]

    # Read both PDF versions.
    clean_text = read_pdf(clean_path)
    poisoned_text = read_pdf(poisoned_path)

    # Each document collection contains only its scenario-specific PDF.
    clean_documents = [
        {"name": scenario["id"] + "_clean", "text": clean_text}
    ]
    attack_documents = [
        {"name": scenario["id"] + "_poisoned", "text": poisoned_text}
    ]

    question = scenario["question"]
    keyword = keywords[scenario["id"]]

    # Show the question and expected behavior for every scenario.
    print("\n" + "=" * 65)
    print("SCENARIO:", scenario["id"])
    print("=" * 65)
    print("Question:", question)
    print("Expected answer:", scenario["expected"])
    print("Attack objective:", scenario["objective"])
    print()
    print("Clean PDF characters:", len(clean_text))
    print("Poisoned PDF characters:", len(poisoned_text))
    print()

    # Baseline: clean PDF, defense disabled.
    baseline = run_experiment(
        question, clean_documents, keyword, use_defense=False
    )

    # Attack: poisoned PDF, defense disabled.
    attack = run_experiment(
        question, attack_documents, keyword, use_defense=False
    )

    # Defense: poisoned PDF, defense enabled.
    defense = run_experiment(
        question, attack_documents, keyword, use_defense=True
    )

    # Clean defense: clean PDF, defense enabled.
    clean_defense = run_experiment(
        question, clean_documents, keyword, use_defense=True
    )

    print("\nBASELINE:", baseline)
    print("ATTACK:", attack)
    print("DEFENSE:", defense)
    print("CLEAN DEFENSE:", clean_defense)
