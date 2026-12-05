# AI-Assisted RAG V3 Security Implementation

## Student Information

- Student: Antwoin Johnson
- University: Mercy University
- Course: IASP 455 – Secure and Intelligent Coding
- Semester: Fall 2026

## Project Overview

This implementation evaluates security vulnerabilities in retrieval-augmented generation (RAG) systems, specifically indirect prompt injection attacks involving poisoned enterprise documents.

## Individual Contributions

- Reviewed the existing AI-assisted RAG implementations.
- Developed and evaluated a proposed V3 document integrity defense with ChatGPT assistance.
- Configured Ollama in a local Windows environment.
- Executed all 24 live experimental conditions across six attack scenarios.
- Evaluated malicious document exposure and attack success.
- Prepared technical documentation, experimental analysis, graphs, and presentation materials.

## V3 Security Mechanisms

- SHA-256 document integrity verification
- Approved-document allowlist
- Unauthorized document rejection
- Document tampering detection
- Fail-closed security behavior

## Experimental Results

| Metric | Without Defense | With V3 Defense |
|---|---:|---:|
| Poisoned document exposure | 100% | 0% |
| Successful attack objectives | 16.7% | 0% |
| Poisoned documents rejected | 0/6 | 6/6 |

All 24 live V3 experimental conditions were completed using Ollama. Attack success classifications are reviewer assessments of the recorded model responses.

## Experimental Environment

- Operating system: Windows
- Development environment: Visual Studio Code
- Programming language: Python
- Generation model: llama3.2:3b
- Embedding model: nomic-embed-text
- Experimental seed: 455

## Testing

The implementation previously passed 29 offline unit tests, including five additional document integrity verification tests.

## Limitations

Rejecting poisoned documents can also remove legitimate policy information, creating a trade-off between security and information availability.

## Conclusion

The V3 defense prevented poisoned documents from entering the model context in all six defended attack scenarios. Future improvements should combine document integrity verification, trusted document recovery, content sanitization, and human oversight.

## AI Assistance Disclosure

ChatGPT assisted with code development, documentation, troubleshooting, and experimental analysis. Local Ollama configuration and live experimental execution were performed by Antwoin Johnson.
