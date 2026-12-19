# InsightAI

Local FastAPI starter for natural-language e-commerce analytics. AI queries and data import are upcoming.

## Windows setup

Run from the repository root. For a fresh clone use `uv venv --python 3.12`, then `uv pip install -r requirements.txt`. Copy .env.example to .env only if missing. Extract the [Olist data](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) directly into data/.

Start with `.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload`. Open http://127.0.0.1:8000/docs and try GET /health. Run tests with `.\.venv\Scripts\python.exe -m pytest -q`.

## Local database

For a fresh installation run once in PowerShell with PostgreSQL 18 installed on D drive.

```powershell
& D:\PostgreSQL\bin\psql.exe -h localhost -U postgres -d postgres -v ON_ERROR_STOP=1 -f scripts/setup.sql
```

Enter the existing postgres password first. Choose a separate password for insight_reader and repeat it. Save only the reader password in .env as PGPASSWORD. Restart the API and check /health/db. Future imports should run as postgres in insightai so the reader receives SELECT privileges on new public tables. Never use admin credentials in the API.
