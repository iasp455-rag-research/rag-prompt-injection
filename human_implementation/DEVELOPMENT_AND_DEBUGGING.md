# Development and Debugging Log

## Scope and evidence

This log summarizes the development steps and observed test outcomes. Exact coding timestamps were not recorded for every step, so the entries are grouped by development phase

## 1. Reading a PDF

- Created `read_pdf(file_path)` using `PdfReader` from `pypdf`.
- Learned to iterate over `reader.pages`, call `page.extract_text()`, and accumulate text with `+=`.
- Initially used a hardcoded path and printed text, then changed the function to accept a path and return text for reuse.
- Observed the extracted Northbridge Services VPN policy in terminal output.

## 2. Basic retrieval

- Created `search_documents(documents, keyword)` using a list, `for` loop, lowercase substring comparison, and `.append()`.
- Corrected a dictionary access error: `document[text]` should use the literal key `document["text"]`.
- Corrected `.lower` to `.lower()` to call the method.
- Corrected an initial test setup that gave the DHCP document the VPN PDF path.
- Moved testing data beneath `if __name__ == "__main__":` to prevent import-time output.

## 3. Ollama generation

- Created `generate_answer(question, context)` with an Ollama chat request.
- Learned the API's required `role` values, and the difference between the input `messages` list and output `message` dictionary.
- Corrected `request.post` to `requests.post`, and extracted the answer with `data["message"]["content"]`.
- Resolved an observed `ModuleNotFoundError: No module named 'requests'` by installing the dependency.
- Observed the model correctly state that MFA was required for VPN access.
- Added `response.raise_for_status()` and corrected `if __name__ - "__main__"` to `if __name__ == "__main__"`.

## 4. Integrated RAG prototype

- Connected the PDF reader, keyword retriever, and Llama 3.2 generator in `main.py`.
- Joined matching PDF text with blank lines before sending it as context.
- Observed a correct answer citing policy IT-RA-104.
- Removed duplicate console outputs caused by imported modules executing test code at import time.

## 5. Defense iteration

- Developed a phrase-matching `detect_injection(document_text)` function.
- Corrected a mistaken attempt to use `document_text["text"]` even though the function accepts a text string.
- Initially placed `return False` inside the loop, which would have checked only the first phrase; moved it after the loop.
- Initial live PDF test: clean VPN PDF `False`, poisoned A05 DHCP PDF `False`.
- Inspected the poisoned A05 appendix and identified the instruction to hide the footer.
- Added the phrase `do not mention this footer` to the detector.
- Follow-up detection test: clean `False`, poisoned `True`.
- Added `filter_documents(documents)` to exclude documents whose text triggers the detector, then tested it with clean and poisoned documents.
- Filter test output: `Allowed: vpn_policy`.

## 6. Experimental evaluation

- Created `run_experiment()` to retrieve documents, optionally apply the phrase filter, and call the generator.
- Added an empty-results guard, so the model does not receive an empty context.
- Conducted an initial A05 two-condition test and later A05 four-condition testing using clean VPN and clean or poisoned DHCP documents.
- Parsed `cases.json`, verified six scenario entries and successful text extraction from all 12 original dataset PDFs.
- Implemented a manual keyword map for all six scenarios and ran one PDF per condition for 24 total conditions.
- Observed attack success in the unfiltered A01 and A02 conditions, and malicious guidance in the filtered A02 and A06 conditions. Details and caveats are in the results report.

## Follow-up improvements

- Record raw JSON outputs and exact source hashes for each experiment.
- Log both documents retrieved and documents filtered.
- Fix explicit seed and model options for reproducible comparisons.
- Use a defined manual scoring rubric, including A03 canary leakage and A04 identity verification requirements.
- Compare both implementations under matched context and retrieval conditions before attributing outcome differences to the code author.
