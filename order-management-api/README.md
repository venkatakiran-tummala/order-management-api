# Order Management API

Starter project for DevForge backend engineering tasks.

This repo intentionally contains a few incomplete/buggy areas so students can practice real-world backend work:

- request validation
- API error handling
- service-layer logic
- status update endpoint
- pagination
- performance-minded filtering

## Tech stack

- Python
- FastAPI
- Pydantic
- Pytest

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

On Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Run tests

```bash
python -m pytest -q
```

Task-specific tests:

```bash
python -m pytest tests/test_order_validation.py -q
python -m pytest tests/test_order_not_found.py -q
python -m pytest tests/test_customer_email_validation.py -q
python -m pytest tests/test_order_status_update.py -q
python -m pytest tests/test_order_pagination.py -q
python -m pytest tests/test_order_history_performance.py -q
```
