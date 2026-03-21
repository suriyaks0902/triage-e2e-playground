# Triage E2E Playground

This repository is intentionally small and imperfect. It is used to test:

- Issue triage classification
- Label suggestion and application
- Reproduce endpoint handoff flow

## Structure

- `app/calc.py`: simple calculator module
- `app/parser.py`: config parser helpers
- `tests/test_calc.py`: baseline tests

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# pyproject.toml sets pytest pythonpath so `app` imports resolve
pytest -q
```

Optional editable install:

```bash
pip install -e ".[dev]"
pytest -q
```
