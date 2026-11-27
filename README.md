# From Zero to Hero in 100 Days — AI Developer Roadmap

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

## Where exactly do I study each day?

Every page inside [`days/`](days/) is an execution sheet, not just a topic label. It includes the day's focused concept, a primary free course or playlist, a direct backup explanation, slides/documentation, a practice link, the build task, a Definition of Done and the 3-hour schedule. Start with [Day 1](days/day-001/README.md), then open the numbered page for the current day.

The complete phase-by-phase source map is in [PHASE_MATERIALS.md](resources/PHASE_MATERIALS.md). Use the primary source first. If the explanation does not suit you, switch to the backup in that same daily page; do not waste time watching two complete courses.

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
