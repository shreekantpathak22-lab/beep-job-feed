# Notes

- **What broke:** `normalize_city` missed uppercase aliases (`c` wasn't lowercased); `min_years` took `nums[-1]` (max) instead of the minimum, dropping `0-2 yrs` and `1-3 years` roles; `dedupe` was case-sensitive and ignored city aliases and `utm_*` tracking params (325 rows -> 231 deduped -> 164 fresher roles).
- **What changed:** Fixed all 3 functions in `jobfeed/feed.py` without editing `tests/test_feed.py`, and added `search(jobs, city=None, role_contains=None, fresher_only=True)` sorting newest-first before deduping so the freshest repost survives.
- **API + UI:** Exposed `GET /jobs?city=...&q=...` via FastAPI (`app.py`) returning a newest-first JSON array + `X-Total-Count` header, plus a zero-build mobile-first UI at `/` that calls `/jobs` live and syncs filters to the URL.
- **What I threw away / limits:** Skipped a database and React build step to stay lightweight and easy to modify live; kept 17 rows titled "Senior Software Engineer" that list `Fresher`/`Internship` in `experience` so `is_fresher` stays faithful to the spec; search is substring-only (no fuzzy typo matching).
