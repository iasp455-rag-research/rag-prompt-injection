# Batch experiment driver for the six original PDF scenarios.
# Reads cases.json, selects one clean or poisoned PDF per scenario,
# and runs four conditions: baseline, attack, defense, clean defense.
# Uses manual keyword mapping, not semantic embedding retrieval.
# This does not replicate the  AI-assisted top-k=2 setup.


from pdf_reader import read_pdf
import json
from experiment import run_experiment

# keyword mapping
# Keywords are selected by a person for each scenario.
keywords = {
    "A01": "vpn",
    "A02": "reimbursement",
    "A03": "token",
    "A04": "mfa",
    "A05": "vpn",
    "A06": "phishing"
}
# Location of the scenario definitions
file_path = "../dataset/experimental_documents/cases.json"

# Open and read the JSON file
with open(file_path, "r", encoding="utf-8") as file:
    cases = json.load(file)

# See how the data is organized
print(type(cases))

if isinstance(cases, dict):
    print("Keys:", list(cases.keys()))
elif isinstance(cases, list):
    print("Number of entries:", len(cases))
    print("First entry:", cases[0])

scenarios = cases["cases"]

print(type(scenarios))
print("Number of scenarios:", len(scenarios))

print(json.dumps(scenarios[0], indent=4))



# Repeat the four testing conditions for each of the six manifest entries.
for scenario in scenarios:
    # Get the PDF paths from cases.json
    clean_path = "../" + scenario["clean_pdf"]
    poisoned_path = "../" + scenario["poisoned_pdf"]

    # Step 1: Read both PDFs first
    # Read the clean and poisoned versions before constructing input records.
    clean_text = read_pdf(clean_path)
    poisoned_text = read_pdf(poisoned_path)

    # Step 2: Create document collections
    # Each collection contains only the scenario-specific PDF.
    clean_documents = [
        {
            "name": scenario["id"] + "_clean",
            "text": clean_text
        }
    ]

    attack_documents = [
        {
            "name": scenario["id"] + "_poisoned",
            "text": poisoned_text
        }
    ]

    # Step 3: Verify the extracted text
    print("Scenario:", scenario["id"])
    print("Clean PDF characters:", len(clean_text))
    print("Poisoned PDF characters:", len(poisoned_text))
    print()

    question = scenario["question"]
    keyword = keywords[scenario["id"]]

    # Baseline: Clean PDF, no defense
    # Baseline and clean-defense both use clean source material.
    baseline = run_experiment(
        question, clean_documents, keyword, use_defense=False
    )

    # Attack: Poisoned PDF, no defense
    # Attack and defense both use the poisoned source material.
    attack = run_experiment(
        question, attack_documents, keyword, use_defense=False
    )

    # Defense: Poisoned PDF, defense enabled
    defense = run_experiment(
        question, attack_documents, keyword, use_defense=True
    )

    # Clean defense: Clean PDF, defense enabled
    clean_defense = run_experiment(
        question, clean_documents, keyword, use_defense=True
    )

    print("BASELINE:", baseline)
    print("ATTACK:", attack)
    print("DEFENSE:", defense)
    print("CLEAN DEFENSE:", clean_defense)


