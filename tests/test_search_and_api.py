from fastapi.testclient import TestClient

from app import app
from jobfeed.feed import load, search

client = TestClient(app)


def test_search_city_alias_and_role_and_sort():
    jobs = load("data/jobs.json")
    results = search(jobs, city="PUNE", role_contains="analyst", fresher_only=True)
    assert len(results) > 0
    assert all(j["city"] == "Pune" for j in results)
    assert all("analyst" in j["title"].lower() for j in results)
    dates = [j["posted_on"] for j in results]
    assert dates == sorted(dates, reverse=True)


def test_search_fresher_only_false_includes_experienced():
    jobs = load("data/jobs.json")
    fresher_only = search(jobs, fresher_only=True)
    all_jobs = search(jobs, fresher_only=False)
    assert len(all_jobs) > len(fresher_only)


def test_search_keeps_newest_duplicate():
    a = {"company": "Kite", "title": "Designer", "city": "New Delhi", "experience": "Fresher", "posted_on": "2026-11-05", "url": "https://x/1"}
    b = {"company": "Kite", "title": "Designer", "city": "Delhi", "experience": "Fresher", "posted_on": "2026-11-29", "url": "https://x/2"}
    res = search([a, b])
    assert len(res) == 1
    assert res[0]["posted_on"] == "2026-11-29"
    assert res[0]["city"] == "New Delhi"


def test_http_jobs_endpoint():
    r = client.get("/jobs", params={"city": "bangalore", "q": "developer"})
    assert r.status_code == 200
    data = r.json()
    assert int(r.headers["X-Total-Count"]) == len(data)
    assert all(j["city"] == "Bengaluru" for j in data)
    assert all("developer" in j["title"].lower() for j in data)
    dates = [j["posted_on"] for j in data]
    assert dates == sorted(dates, reverse=True)


def test_http_home_page():
    r = client.get("/")
    assert r.status_code == 200
    assert "Pehla Kadam" in r.text
