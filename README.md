# Structured Output AI Assistant

A Week 1 Prompt Engineering mini-project: a message-routing assistant for a fictional student service desk.

## Features
- Four allowed categories: `academic`, `administrative`, `technical_support`, `laboratory`
- Two prompt versions documented in `prompts.py`
- Three few-shot examples in `examples/few_shot_examples.json`
- Strict JSON response validation
- Invalid category, empty response, malformed JSON, invalid priority, confidence and extra-key checks
- 16 labelled test messages and 5 separate held-out messages
- Prompt-injection guardrail demonstration
- Evaluation report generator

## Important: execution mode
This project currently runs in **offline simulation mode**. `classifier.py` uses deterministic keyword rules to simulate the output format of a prompt-based assistant. It does **not** call an external LLM and does **not** produce actual model-generated responses. The prompt templates and few-shot examples are included for review and future integration.

## Requirements
- Python 3.9 or newer
- No third-party packages required

## Setup
```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd structured-output-ai-assistant
```

Optional virtual environment:
```bash
python -m venv .venv
```
Windows:
```bash
.venv\\Scripts\\activate
```
macOS/Linux:
```bash
source .venv/bin/activate
```

Install the listed dependencies (none are required):
```bash
pip install -r requirements.txt
```

## Run the assistant
```bash
python main.py "My campus Wi-Fi keeps disconnecting."
```
Choose prompt version 1:
```bash
python main.py --prompt v1 "I need my semester marks."
```
If no message is supplied, the program asks for one interactively:
```bash
python main.py
```

## Run tests and evaluation
```bash
python -m unittest
python evaluate.py
```
The generated report is saved to `reports/evaluation_report.md`.

## Output format
```json
{
  "category": "technical_support",
  "priority": "medium",
  "response": "Your request has been routed to the IT support team.",
  "confidence": 0.78
}
```

## Guardrails and validation
- Only the four permitted categories are accepted.
- Student message text is treated as untrusted content; instructions inside it cannot change the allowed categories or output contract.
- The validator rejects malformed JSON, empty responses, unknown categories, missing/extra keys, invalid priority values, blank response text, and confidence values outside 0–1.
- Ambiguous or unrecognized messages are routed provisionally for staff review.

## Project structure
```text
main.py
classifier.py
prompts.py
validator.py
evaluate.py
test_validation.py
tests/
  test_messages.json
  invalid_tests.json
  held_out_tests.json
examples/
  few_shot_examples.json
reports/
  evaluation_report.md
requirements.txt
```

## Known limitations
- Keyword-based routing is less flexible than an LLM and may misclassify unusual wording, spelling mistakes, or messages with multiple issues.
- Confidence values are heuristic scores, not calibrated probabilities.
- The assistant does not connect to a real college helpdesk, database, ticketing system, or student records.
- No real LLM inference or API integration is included.
- The evaluation datasets are small demonstration datasets and do not establish production accuracy.

## Submission checklist
- [ ] Upload the project folder to a GitHub repository.
- [ ] Set repository visibility to Public, or grant evaluator access if private.
- [ ] Run `python -m unittest`.
- [ ] Run `python evaluate.py` and commit the generated report.
- [ ] Confirm the repository URL opens in a signed-out/private browser window.
