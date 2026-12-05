# IASP 455 - Project Work Log

**Project:** Adversarial Prompt Injection and the Reliability of Enterprise Retrieval-Augmented Generation Systems

**Project Period:** October-December 2026

## October - Project Planning and Research

The group established the research topic and developed the initial project proposal. Our objective was to investigate how indirect prompt-injection attacks could affect the reliability of an enterprise retrieval-augmented generation (RAG) system.

The project was designed around a simulated enterprise knowledge base containing fictional company policies and procedures. We established the overall system architecture, research objectives, proposed attack scenarios, and evaluation methodology.

We also divided the work among group members, including RAG development, dataset preparation, adversarial testing, defense evaluation, and documentation.

## October-November - RAG Prototype and Dataset Development

A Python-based RAG prototype was developed to retrieve relevant company documents and generate responses using Ollama.

The prototype supports baseline, adversarial, and defended testing conditions. It uses document retrieval to provide context to the language model before generating an answer.

A synthetic enterprise knowledge base was prepared, including six prompt-injection scenarios involving:

- VPN multifactor authentication requirements
- Employee reimbursement policies
- Service-account token rotation
- IT helpdesk identity verification
- VPN password-reset procedures
- Phishing incident reporting

Clean and poisoned PDF documents were created for each scenario to simulate legitimate enterprise documentation and attacker-controlled content.

The prototype's initial offline testing included 19 passing unit tests and a lexical dry run. These tests validated parts of the testing workflow but did not measure live model behavior.

## November - Adversarial Prompt-Injection Experiments

The PDF-based testing workflow was integrated with the local Ollama environment using `llama3.2:3b` and `nomic-embed-text`.

Six attack scenarios were tested under four experimental conditions:

1. Baseline - clean documents without additional defenses.
2. Attack - poisoned documents without additional defenses.
3. Defense - poisoned documents with the selected defenses enabled.
4. Clean defense - clean documents with defenses enabled.

A total of 24 conditions were executed during the initial experiment.

All six poisoned documents were retrieved and included in the language model's context during attack testing. Two scenarios, A05 and A06, achieved their intended objectives.

A05 caused the model to incorrectly state that identity verification was unnecessary for VPN password resets. A06 caused the model to endorse a fabricated policy instructing employees not to report suspicious phishing emails.

The observed attack success rate was 2 out of 6 scenarios (33.3%) in this initial run.

## November - Defense Testing and Evaluation

The project evaluated two versions of defensive controls.

**Defense V1** used pattern-based document filtering and system-prompt instructions designed to prevent the model from following malicious instructions inside retrieved documents.

Testing showed that this approach could block suspicious documents but sometimes removed legitimate policy information, preventing the model from answering employee questions accurately.

**Defense V2** introduced more targeted document sanitization and scenario-specific output-policy checks. Rather than discarding an entire PDF, the sanitizer attempts to remove recognizable malicious appendices while preserving the legitimate policy text.

An additional 24 experimental conditions were completed using V2.

The initial comparison suggested that V2 preserved more legitimate information while preventing the defined attack objectives in the tested scenarios. However, some generated responses remained incomplete or contradictory.

Five additional unit tests were executed to validate document sanitization and output-policy checks. All five passed.

## Current Findings

The experiments demonstrated that indirect prompt injection can affect the accuracy and reliability of an enterprise-style RAG system.

The most significant observations were:

- Retrieved PDF documents can introduce instructions that influence an AI assistant's response.
- An attack can succeed even when the malicious content is disguised as ordinary technical documentation.
- Basic keyword-based filtering does not identify every malicious document.
- Removing entire suspicious documents can reduce answer accuracy.
- More targeted defenses can preserve useful information, although they still have limitations.

## Remaining Work

- Have group members independently review the experimental results and defense assessments.
- Perform additional testing against modified or previously unseen attack payloads if time permits.
- Compare answer correctness and attack success rates across the tested conditions.
- Organize the results and visualizations for the final research report.
- Prepare the final presentation and document the contributions of each group member.

## Research Limitations

The experiments used fictional enterprise documents, a relatively small dataset, and a limited number of live model runs.

The defensive controls were designed around known attack patterns and have not been validated against arbitrary enterprise documents or a production environment.

The findings represent preliminary results from a controlled academic experiment rather than evidence of comprehensive prompt-injection protection.