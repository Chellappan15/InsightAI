from pathlib import Path
import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")
app = FastAPI(title="InsightAI")


@app.get("/health")
def health():
    return {"status": "ok", "csv_files": len(list((ROOT / "data").glob("*.csv")))}


@app.get("/health/db")
def database():
    try:
        with psycopg.connect(connect_timeout=3) as conn:
            conn.execute("SELECT 1").fetchone()
    except psycopg.Error:
        raise HTTPException(503, "Check PostgreSQL and local .env settings") from None
    return {"status": "connected"}
