# Setup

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
.venv\Scripts\Activate.ps1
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
