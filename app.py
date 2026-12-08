"""Minimal FastAPI server exposing GET /jobs and a mobile-first UI at /."""
from collections import Counter
from pathlib import Path

from fastapi import FastAPI, Query, Response
from fastapi.responses import FileResponse

from jobfeed.feed import load, search

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "jobs.json"
INDEX_PATH = BASE_DIR / "static" / "index.html"

app = FastAPI(title="Pehla Kadam Job Feed", version="1.0.0")
RAW_JOBS = load(DATA_PATH)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(INDEX_PATH)


@app.get("/jobs")
def list_jobs(
    response: Response,
    city: str | None = Query(default=None, description="City name or alias (e.g. Pune, bangalore)"),
    q: str | None = Query(default=None, description="Substring to match in job title"),
    fresher_only: bool = Query(default=True, description="Only include 0-1 yr / fresher / intern roles"),
):
    results = search(RAW_JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    response.headers["X-Total-Count"] = str(len(results))
    return results


@app.get("/cities")
def list_cities(fresher_only: bool = Query(default=True)):
    results = search(RAW_JOBS, fresher_only=fresher_only)
    counts = Counter(j["city"] for j in results)
    return [{"city": c, "count": counts[c]} for c in sorted(counts)]
