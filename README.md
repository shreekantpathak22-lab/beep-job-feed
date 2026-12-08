# Pehla Kadam Job Feed

Cleans `data/jobs.json` (325 posts -> 231 deduplicated -> 164 fresher roles), exposes `search()` in `jobfeed/feed.py`, and serves `GET /jobs` plus a lightweight mobile-first UI at `/`.

## Run locally
```bash
pip install -r requirements.txt
pytest -q
uvicorn app:app --reload
```

## Endpoints
- `GET /` — mobile-first job feed UI (URL-synced filters, live API backed)
- `GET /jobs?city=Pune&q=analyst&fresher_only=true` — JSON array sorted newest first (`X-Total-Count` header included)
- `GET /cities` — normalized city list with role counts
