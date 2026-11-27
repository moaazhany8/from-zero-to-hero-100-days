from pathlib import Path
import csv

ROOT = Path('/home/ubuntu/from-zero-to-hero-100-days')
(ROOT / 'resources').mkdir(parents=True, exist_ok=True)
(ROOT / 'projects').mkdir(parents=True, exist_ok=True)
(ROOT / 'notion').mkdir(parents=True, exist_ok=True)

readme = '''# From Zero to Hero in 100 Days — AI Developer Roadmap

A **free, project-first, 100-day roadmap** for becoming an AI Developer in 3 hours/day.

> Python → Git/Linux/APIs → Math → Data → Machine Learning → Deep Learning → NLP/Transformers → LLM Apps → RAG → Agents → Deployment

This roadmap synthesizes the strongest parts of several public roadmaps, then removes repetition and weak projects. It deliberately mixes Arabic explanations with high-quality English material. **No paid course is required.**

## What you will have after 100 days

- 7 portfolio-grade projects, including a deployed Arabic RAG application.
- A working understanding of the math behind ML and neural networks.
- Classical ML with scikit-learn and deep learning with PyTorch.
- NLP, transformers, LLM APIs, structured outputs, RAG, agents and evaluation.
- GitHub habits, APIs, FastAPI, Docker, testing, security and deployment.

## Time contract: 3 hours/day

Every day follows the same rhythm:

- **45–60 min:** learn one focused concept from the linked material.
- **90–105 min:** code from scratch or extend the current project.
- **20–30 min:** write notes, run tests, commit to GitHub and record one question.

If a day is too dense, take two days. Do not skip the deliverable just to preserve the calendar.

## Start here

1. Read [ROADMAP.md](ROADMAP.md).
2. Install the tools using [SETUP.md](SETUP.md).
3. Create one branch per week and one commit per completed day.
4. Use [PROJECTS.md](PROJECTS.md) for acceptance criteria; a project is not done because the notebook runs.
5. Import [notion/NOTION_DATABASE.csv](notion/NOTION_DATABASE.csv) into Notion, then use [notion/NOTION_HOME.md](notion/NOTION_HOME.md) as the dashboard page.

## The seven projects

| Project | Days | What it proves |
|---|---:|---|
| Data Quality & Insight Report | 1–14 | Python, Git, APIs, data cleaning and communication |
| Production ML Predictor | 15–32 | Math, scikit-learn, evaluation, leakage prevention and API serving |
| PyTorch Vision Lab | 33–48 | Neural networks, training loops, CNNs and transfer learning |
| Arabic NLP Classifier | 49–60 | Text preprocessing, TF-IDF, transformers and error analysis |
| Structured LLM Extractor | 61–70 | LLM API use, JSON schemas, retries, cost and tests |
| Arabic RAG Knowledge Assistant | 71–88 | Retrieval, citations, evaluation, security and multilingual documents |
| AI Developer Capstone | 89–100 | Agent tools, FastAPI, Docker, deployment and portfolio quality |

## Ground rules

- One primary resource per topic; do not collect ten courses.
- Code every day. Watching does not count as completion.
- Use public, licensed data and remove personal information.
- Never commit API keys. Use `.env` locally and GitHub Secrets in CI.
- Do not build a generic “chat with PDF” demo without evaluation, citations and a real user/problem.
- The roadmap is free. Cloud/API usage may have optional costs; every API task has a local/open-model alternative noted in the resources.

## License

MIT. Keep attribution to the original educators and respect each linked resource's license.
'''
(ROOT / 'README.md').write_text(readme, encoding='utf-8')

setup = '''# Setup

## Required

- Python 3.11+
- Git and a GitHub account
- VS Code or another editor
- A browser
- Google Colab is acceptable if your computer is weak

## Create the environment

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
pip install -U pip
pip install numpy pandas matplotlib seaborn scikit-learn jupyter requests python-dotenv pytest fastapi uvicorn pydantic
```

Install PyTorch using the official selector because the command differs by CPU/GPU: https://pytorch.org/get-started/locally/

For later phases:

```bash
pip install transformers datasets evaluate sentence-transformers faiss-cpu
pip install langchain langchain-community langgraph pypdf
```

Use the smallest dependency set needed for each project. Pin versions in the project's own `requirements.txt` when you publish it.

## API keys

Days 61 onward can use any OpenAI-compatible provider, a local Ollama model, or Hugging Face models. The provider is not the skill. Keep keys in `.env`, never in code:

```env
MODEL_API_KEY=replace_me
MODEL_BASE_URL=https://example.com/v1
```

## Daily Git workflow

```bash
git checkout -b week-01-foundations
git add .
git commit -m "day 01: complete python foundations"
git push -u origin week-01-foundations
```

## Definition of done

A day is complete only when the code runs, the deliverable exists, the README/notes explain what you learned, and the commit is on GitHub.
'''
(ROOT / 'SETUP.md').write_text(setup, encoding='utf-8')

resources = '''# Free Resources — Arabic first, English when stronger

All links below are free to access as learning material. A platform may offer an optional paid certificate; the certificate is never required.

## Arabic resources

- [Elzero Web School — Python](https://elzero.org/category/courses/python-course/)
- [Elzero — Git and GitHub](https://elzero.org/category/courses/git-and-github/)
- [Codezilla — Python/OOP](https://www.youtube.com/@Codezilla)
- [Hesham Asem — Data/ML playlists](https://www.youtube.com/@HeshamAsem)
- [Big Data بالعربي — data and SQL](https://www.youtube.com/@BigDataArabic)
- [CampusX — Arabic math, data and ML explanations](https://www.youtube.com/@campusx-official)
- [Arabic AI/ML resources roadmap](https://github.com/aadi1011/AI-ML-Roadmap-from-scratch)
- [CAT Reloaded roadmap with Arabic options](https://github.com/mhmdkardosha/CAT-Reloaded-2025-Data-Science-Roadmap)
- [Microsoft Learn Arabic AI fundamentals](https://learn.microsoft.com/ar-sa/training/paths/get-started-with-artificial-intelligence/)

## English foundations

- [CS50P — Introduction to Programming with Python](https://cs50.harvard.edu/python/)
- [Pro Git book](https://git-scm.com/book/en/v2)
- [Python official tutorial](https://docs.python.org/3/tutorial/)
- [Kaggle Learn](https://www.kaggle.com/learn)
- [3Blue1Brown — Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr)
- [MIT 18.06 Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
- [Khan Academy Statistics and Probability](https://www.khanacademy.org/math/statistics-probability)
- [StatQuest](https://www.youtube.com/@statquest)
- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [PyTorch Tutorials](https://pytorch.org/tutorials/)
- [fast.ai Practical Deep Learning](https://course.fast.ai/)
- [Stanford CS231n](https://cs231n.github.io/)
- [Stanford CS224n](https://web.stanford.edu/class/cs224n/)
- [Hugging Face Course](https://huggingface.co/learn/nlp-course/chapter1/1)
- [Andrej Karpathy — Neural Networks: Zero to Hero](https://github.com/karpathy/nn-zero-to-hero)
- [FastAPI documentation](https://fastapi.tiangolo.com/)
- [Docker Get Started](https://docs.docker.com/get-started/)
- [GitHub Skills](https://skills.github.com/)

## LLM, RAG and agents

- [OpenAI Cookbook](https://cookbook.openai.com/)
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1)
- [LangChain retrieval docs](https://python.langchain.com/docs/concepts/retrieval/)
- [LlamaIndex RAG docs](https://docs.llamaindex.ai/en/stable/understanding/rag/)
- [FAISS getting started](https://github.com/facebookresearch/faiss/wiki/Getting-started)
- [Pinecone Learn — RAG](https://www.pinecone.io/learn/retrieval-augmented-generation/)
- [LangGraph docs](https://langchain-ai.github.io/langgraph/)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/)

## Free/local alternatives

- Run models locally with [Ollama](https://ollama.com/).
- Use [Google Colab](https://colab.research.google.com/) for notebooks.
- Use scikit-learn/PyTorch locally before calling an API.
- Use small open models from [Hugging Face](https://huggingface.co/models) when possible.
'''
(ROOT / 'resources' / 'FREE_RESOURCES.md').write_text(resources, encoding='utf-8')

phases = [
('Phase 1 — Foundations', 1, 10, [
('Python fluency', 'Variables, control flow, functions, collections; solve 10 short problems.', 'Finish a CLI temperature/unit converter with tests.'),
('Functions and modules', 'Functions, imports, packages, exceptions, readable naming.', 'Build a CLI expense tracker using modules.'),
('Files and data formats', 'CSV, JSON, pathlib, context managers, basic logging.', 'Read a JSON file, validate it, export clean CSV.'),
('OOP for projects', 'Classes, dataclasses, composition, when not to use OOP.', 'Refactor the expense tracker with a small domain model.'),
('Git basics', 'init, add, commit, log, branches, remotes, meaningful messages.', 'Create the roadmap repo and push the first four days.'),
('GitHub workflow', 'README, issues, pull requests, .gitignore, project structure.', 'Open a self-review issue and close it with a PR.'),
('Linux and environments', 'terminal navigation, venv, pip, environment variables.', 'Create reproducible setup instructions.'),
('HTTP and APIs', 'URLs, methods, status codes, headers, JSON, requests.', 'Call a public API and handle 200/400/500 responses.'),
('API practice', 'pagination, timeouts, retries, rate limits.', 'Build a resilient API collector with cached raw data.'),
('Foundation checkpoint', 'Review Python, Git, APIs; clean your repository.', 'Project 1 kickoff: data quality and insight report.'),
]),
('Phase 2 — Math and Data', 11, 22, [
('NumPy arrays', 'shape, dtype, indexing, broadcasting.', 'Implement vector operations and tests.'),
('Matrix operations', 'dot product, matrix multiplication, transpose, norms.', 'Implement a tiny linear algebra notebook.'),
('Vectors as features', 'feature vectors, distance, cosine similarity.', 'Compare documents/images using cosine similarity.'),
('Descriptive statistics', 'mean, median, variance, standard deviation, outliers.', 'Write a statistical profile for a real dataset.'),
('Probability', 'events, conditional probability, Bayes intuition.', 'Simulate a spam-filter probability example.'),
('Distributions and sampling', 'normal/binomial intuition, sampling bias, bootstrap.', 'Estimate uncertainty with a bootstrap notebook.'),
('Correlation and causation', 'correlation, confounding, leakage warning.', 'Write a one-page analysis of misleading correlations.'),
('Derivatives', 'slope, partial derivatives, gradient intuition.', 'Visualize a one-dimensional loss surface.'),
('Gradient descent', 'loss, learning rate, iterations, convergence.', 'Implement linear regression with gradient descent.'),
('Pandas cleaning', 'missing values, duplicates, types, groupby, merge.', 'Clean a messy public CSV with a data dictionary.'),
('Visualization', 'matplotlib, seaborn, honest charts, storytelling.', 'Publish an EDA notebook with 6 meaningful plots.'),
('Data checkpoint', 'train/test split, scaling, encoding, leakage.', 'Finish Project 1 with a reproducible insight report.'),
]),
('Phase 3 — Machine Learning', 23, 42, [
('ML framing', 'features, labels, baseline, generalization.', 'Define a prediction problem and baseline metric.'),
('Linear regression', 'OLS intuition, residuals, regularization.', 'Implement and evaluate regression with sklearn.'),
('Classification', 'logistic regression, probabilities, thresholds.', 'Build a binary classifier and confusion matrix.'),
('Trees', 'decision trees, splits, impurity, interpretability.', 'Compare tree depth and overfitting.'),
('Ensembles', 'random forest, gradient boosting, XGBoost concept.', 'Compare three ensemble models.'),
('KNN and SVM', 'distance, margins, scaling requirements.', 'Run a controlled model comparison.'),
('Clustering', 'K-Means, choosing k, cluster limitations.', 'Segment customers and describe clusters.'),
('PCA', 'variance, dimensionality reduction, visualization.', 'Visualize a high-dimensional dataset in 2D.'),
('Feature engineering', 'encoding, interactions, dates, text basics.', 'Create a documented feature table.'),
('Metrics', 'accuracy, precision, recall, F1, ROC-AUC, PR-AUC.', 'Choose metrics for three business scenarios.'),
('Cross-validation', 'validation strategy, leakage, nested thinking.', 'Use cross-validation and explain variance.'),
('Imbalance', 'class weights, resampling, threshold tuning.', 'Improve a minority-class detector without hiding recall.'),
('Tuning', 'grid/random search, reproducibility, model cards.', 'Tune a model and save config plus results.'),
('Pipelines', 'ColumnTransformer, preprocessing+model pipeline.', 'Build a leak-resistant pipeline.'),
('Model interpretation', 'permutation importance, SHAP concept, error slices.', 'Write an error analysis with 3 failure groups.'),
('Save and load', 'joblib, versioning, input schema validation.', 'Package a model artifact and prediction script.'),
('FastAPI intro', 'endpoint, Pydantic schema, validation.', 'Serve the model locally through `/predict`.'),
('Testing ML APIs', 'unit tests, API tests, bad inputs.', 'Add tests for happy and failure paths.'),
('ML project build', 'assemble data, model, API and README.', 'Project 2: production ML predictor.'),
('ML checkpoint', 'demo, metrics, limitations and next steps.', 'Deploy or record a reproducible local demo.'),
]),
('Phase 4 — Deep Learning and Vision', 43, 60, [
('Neural network anatomy', 'perceptron, layers, activations, logits.', 'Draw and code a tiny network.'),
('Loss functions', 'MSE, cross-entropy, logits and probabilities.', 'Compare losses on toy predictions.'),
('Backpropagation', 'chain rule, gradients, computational graph.', 'Implement a two-layer network with NumPy.'),
('Optimization', 'SGD, momentum, Adam, learning-rate schedules.', 'Plot training curves for three optimizers.'),
('PyTorch tensors', 'tensor shapes, device, autograd.', 'Recreate the NumPy network in PyTorch.'),
('Datasets and loaders', 'Dataset, DataLoader, batching, transforms.', 'Build a reusable data pipeline.'),
('Training loop', 'train/eval modes, checkpoints, validation.', 'Train a classifier with early stopping.'),
('Regularization', 'dropout, weight decay, augmentation, overfitting.', 'Run an overfit diagnosis experiment.'),
('CNN intuition', 'convolution, receptive fields, pooling.', 'Visualize filters and feature maps.'),
('CNN in PyTorch', 'CNN architecture and metrics.', 'Train a small image classifier.'),
('Transfer learning', 'pretrained features, freezing, fine-tuning.', 'Compare from-scratch vs pretrained model.'),
('Computer vision data', 'augmentation, imbalance, image leakage.', 'Create a dataset card and split policy.'),
('Detection concepts', 'boxes, IoU, NMS, mAP.', 'Calculate IoU and inspect false positives.'),
('YOLO inference', 'use a pretrained detector safely.', 'Run detection on a short video and measure speed.'),
('PyTorch project build', 'package inference and visual results.', 'Project 3: vision lab with a small UI.'),
('Deep learning review', 'debugging dimensions, learning curves, checkpoints.', 'Write a DL troubleshooting guide.'),
('DL checkpoint', 'clean code, saved weights, reproducible run.', 'Publish Project 3 with a two-minute demo.'),
('Branch decision', 'choose NLP/LLM as the main specialization.', 'Keep CV as a completed portfolio project.'),
]),
('Phase 5 — NLP, Transformers and LLMs', 61, 75, [
('Text pipeline', 'normalization, tokenization, labels, leakage.', 'Build a clean Arabic/English text dataset.'),
('TF-IDF', 'bag of words, n-grams, sparse features.', 'Train a classical text classifier.'),
('Embeddings', 'semantic vectors, similarity, limitations.', 'Build a semantic similarity demo.'),
('RNN/LSTM intuition', 'sequence modeling and why attention helps.', 'Explain a sequence task in your own notes.'),
('Attention', 'Q/K/V, self-attention, positional information.', 'Compute attention on a toy example.'),
('Transformers', 'encoder/decoder, masked attention, pretraining.', 'Draw the Transformer data flow from memory.'),
('Hugging Face', 'tokenizer, model, pipeline, datasets.', 'Run a pretrained classifier.'),
('Arabic NLP', 'dialect variation, normalization, evaluation.', 'Build an Arabic sentiment or intent classifier.'),
('LLM APIs', 'messages, context, temperature, retries, timeouts.', 'Build a command-line assistant with logging.'),
('Structured output', 'JSON schema, validation, repair strategy.', 'Project 4 kickoff: structured extractor.'),
('Tools and function calling', 'tool schema, validation, safe execution.', 'Add a calculator tool with allowlisted operations.'),
('Cost and latency', 'tokens, caching, batching, fallback model.', 'Record cost/latency for 20 test inputs.'),
('Fine-tuning decisions', 'prompt vs RAG vs fine-tuning; LoRA concept.', 'Write a decision memo for a real use case.'),
('LLM evaluation', 'golden set, criteria, judge limitations.', 'Create 30 test cases and score outputs.'),
('LLM checkpoint', 'ship extractor with schema and tests.', 'Finish Project 4 and publish results.'),
]),
('Phase 6 — RAG and Agents', 76, 100, [
('RAG framing', 'when RAG helps, retrieval vs generation failure.', 'Choose a real Arabic document collection.'),
('Document loading', 'PDF, Markdown, HTML, scanned pages, metadata.', 'Load and inspect three messy documents.'),
('Cleaning and chunking', 'structure-aware chunks, overlap, metadata.', 'Compare two chunking strategies.'),
('Embeddings', 'model choice, multilingual support, cosine search.', 'Build semantic search without a vector DB.'),
('Vector database', 'FAISS/Chroma, filters, indexing, updates.', 'Index documents and query with metadata filters.'),
('First RAG', 'retrieve, prompt, answer, refusal.', 'Build the first end-to-end RAG pipeline.'),
('Citations', 'claim-to-source links, evidence checks.', 'Return citations for every factual answer.'),
('RAG evaluation', 'retrieval hit rate, faithfulness, answer quality.', 'Create 30 questions with expected evidence.'),
('Hybrid and reranking', 'keyword+semantic search, reranking intuition.', 'Compare baseline and hybrid retrieval.'),
('RAG security', 'prompt injection, poisoned docs, PII, access.', 'Write and block 10 attack cases.'),
('RAG project build', 'Arabic domain assistant, UI, tests.', 'Project 5: build the assistant.'),
('RAG project hardening', 'latency, cost, caching, feedback.', 'Measure and improve one bottleneck.'),
('RAG release', 'README, architecture, demo, limitations.', 'Deploy Project 5 or publish a fully reproducible local demo.'),
('Agent vs workflow', 'use deterministic workflows first.', 'Turn one RAG feature into a safe workflow.'),
('Tool calling', 'schemas, permissions, retries, timeouts.', 'Build an agent with two read-only tools.'),
('State and memory', 'short-term state, durable state, privacy.', 'Persist task state without storing secrets.'),
('Human approval', 'high-impact actions, confirmation gates.', 'Require approval before any write action.'),
('FastAPI service', 'routes, Pydantic, streaming, auth basics.', 'Expose the assistant through a clean API.'),
('Docker', 'container, env vars, health checks, compose.', 'Dockerize the service and run it locally.'),
('Testing and CI', 'pytest, regression set, GitHub Actions.', 'Block a deliberately worse prompt/model release.'),
('Observability', 'errors, latency, tokens, cost, user feedback.', 'Add structured logs and a small metrics report.'),
('Capstone design', 'requirements, user, data, architecture, risk.', 'Project 6 kickoff: choose a real user/problem.'),
('Capstone build 1', 'implement core workflow and baseline.', 'Working vertical slice with one real user path.'),
('Capstone build 2', 'add retrieval/tools and validation.', '30-case evaluation set and security tests.'),
('Capstone ship', 'deploy, document, demo and reflect.', 'Project 6 live or reproducible with screenshots.'),
])]

roadmap = '''# 100-Day Roadmap (3 hours/day)\n\n**Definition:** one day = one focused concept + one concrete deliverable. The source links live in [resources/FREE_RESOURCES.md](resources/FREE_RESOURCES.md). Prefer the Arabic option when listed; use English when it is clearer or more complete.\n\n'''
for title, start, end, days in phases:
    roadmap += f'## {title} — Days {start}–{end}\n\n'
    for i, (topic, learn, deliver) in enumerate(days):
        day = start + i
        roadmap += f'### Day {day:03d} — {topic}\n- **Learn:** {learn}\n- **Build:** {deliver}\n- **Done when:** code is committed, notes are written, and the deliverable is linked in your daily log.\n\n'
(ROOT / 'ROADMAP.md').write_text(roadmap, encoding='utf-8')

projects = '''# Project Specifications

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
'''
(ROOT / 'PROJECTS.md').write_text(projects, encoding='utf-8')

notion_home = '''# From Zero to Hero in 100 Days — Notion Home

## Goal

Become an AI Developer in 100 days at 3 hours/day by completing one focused concept and one deliverable every day.

## Dashboard blocks

- Progress: roll up `Status = Done` from the imported database.
- Current phase: filter the database to `Status = In progress`.
- This week: filter by the current week.
- Projects: filter `Type = Project`.
- Review queue: filter `Review = Needed`.

## Daily operating system

1. Learn for 45–60 minutes.
2. Build for 90–105 minutes.
3. Write notes, test, commit and update the row for 20–30 minutes.

## Completion rule

A day is complete only when its deliverable exists, the code runs, the notes are written and the GitHub commit is linked.

## Import

Import `NOTION_DATABASE.csv` as a database. Add views for Board by Phase, Calendar by Date, Table by Status and Gallery by Project. Paste the GitHub repository URL into the `GitHub URL` property once the repo is live.
'''
(ROOT / 'notion' / 'NOTION_HOME.md').write_text(notion_home, encoding='utf-8')

rows = []
for title, start, end, days in phases:
    phase = title.split(' — ')[0]
    for i, (topic, learn, deliver) in enumerate(days):
        day = start + i
        typ = 'Project' if day in {14, 32, 48, 60, 70, 88, 100} else 'Study + Build'
        rows.append([day, f'Day {day:03d}', phase, topic, deliver, 'Not started', 3, typ, '', 'Needed'])
with open(ROOT / 'notion' / 'NOTION_DATABASE.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f)
    w.writerow(['Day', 'Title', 'Phase', 'Topic', 'Deliverable', 'Status', 'Hours', 'Type', 'GitHub URL', 'Review'])
    w.writerows(rows)

changelog = '''# Changelog

## v1.0 — From Zero to Hero in 100 Days

- Synthesized free Arabic and English resources.
- Designed for 3 hours/day and a learner who knows Python basics.
- Added seven project specifications with acceptance criteria.
- Added RAG evaluation, security, cost and deployment requirements.
- Added a Notion CSV database and dashboard instructions.
'''
(ROOT / 'CHANGELOG.md').write_text(changelog, encoding='utf-8')

# Small .gitignore
(ROOT / '.gitignore').write_text('.venv/\n__pycache__/\n.env\n.ipynb_checkpoints/\n*.pyc\n.DS_Store\n', encoding='utf-8')
print('generated', len(rows), 'daily rows')
