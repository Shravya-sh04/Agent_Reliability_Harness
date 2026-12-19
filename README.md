# Agent Tool-Call Reliability Test Harness

A beginner-friendly prototype for testing whether a local AI model selects
the expected tool and supplies the expected arguments. Tool execution is
mocked; this project does not call real external services.

## Requirements
- Python 3.10+
- Ollama installed and running
- A model pulled in Ollama, for example: `ollama pull qwen2.5:3b`

## Setup (Windows PowerShell)
Open a terminal in the project root:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Make sure Ollama is running and the model is available:

```powershell
ollama list
```

## Generate scenarios
```powershell
python generate_scenarios.py
```
This creates 120 YAML scenarios under `scenarios/easy`.

## Run tests
```powershell
python run_tests.py
```

## Launch dashboard
```powershell
streamlit run app.py
```

## Current scope and limitations
- Current scenario generator creates 120 basic positive tool-call cases.
- The runner currently evaluates the first tool call returned by the model.
- Repeated trials, prompt-style comparisons, second-model comparisons,
  refusal scenarios, and deeper JSON Schema validation are not yet complete.
- Results are stored locally in `reliability.db` after the first run.
- Do not treat a high pass rate on these generated cases as proof of
  production reliability.
