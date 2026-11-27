# Project Specifications

These projects are deliberately stronger than tutorial clones. Each one needs a user, a baseline, tests, a README and a short demo.

## 1. Data Quality & Insight Report — Days 1–14

**Problem:** turn a messy public dataset into decisions someone can act on.

**Requirements:** raw/processed data separation, data dictionary, cleaning report, six honest visualizations, three actionable findings, limitations, reproducible script and notebook.

**Avoid:** copying a Kaggle notebook without explaining choices.

## 2. Production ML Predictor — Days 15–32

Choose churn, fraud, demand or another non-sensitive public problem. Build a leak-resistant preprocessing pipeline, compare at least three models, select metrics based on cost of errors, perform slice-based error analysis, save the model, expose `/health` and `/predict`, validate input with Pydantic and test bad inputs.

**Acceptance:** a stranger can clone, install and run a local prediction in under five minutes.

## 3. PyTorch Vision Lab — Days 33–48

Train a small CNN and compare it with transfer learning. Include class balance, augmentation policy, learning curves, confusion matrix, example failures, saved weights and a simple Streamlit/Gradio demo.

**Acceptance:** report validation metrics, inference time and at least five failure examples.

## 4. Arabic NLP Classifier — Days 49–60

Build a useful classifier for Arabic intent, sentiment or support routing. Compare TF-IDF baseline with a transformer. Document normalization, dialect limitations, class balance, precision/recall by class and errors.

**Acceptance:** 100+ labeled examples, reproducible split, baseline comparison and model card.

## 5. Structured LLM Extractor — Days 61–70

Extract fields from invoices, job descriptions or support tickets into a strict JSON schema. Validate fields, retry safely, flag uncertainty and measure cost/latency.

**Acceptance:** 30 test cases, field-level accuracy, invalid-output rate and a local fallback path.

## 6. Arabic RAG Knowledge Assistant — Days 71–88

Use a licensed Arabic document collection in one domain: university policies, public regulations, product manuals or company FAQs. Load, clean, chunk, embed, retrieve and answer with citations. Include “I don’t know”, metadata filters, evaluation and security tests.

**Acceptance:** 30-question golden set, retrieval hit rate, answer/faithfulness score, 10 prompt-injection tests, no secrets, and a visible source for each answer.

## 7. AI Developer Capstone — Days 89–100

Combine the strongest pieces into a real assistant. Examples: a research assistant with cited reports, a data-question assistant with read-only SQL, or a document operations assistant with human approval.

**Required:** architecture diagram, API, Docker, authentication or access control, logs, tests, cost estimate, latency report, deployment, README and two-minute demo.

**Do not build:** a generic PDF chatbot, an autonomous agent that can send/delete/pay without approval, or a medical/legal/credit decision system.
