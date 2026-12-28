"""Download every ClinicalTrials.gov trial matching HR+/HER2- breast cancer.

Uses the ClinicalTrials.gov API version 2 and saves the full, unfiltered
records to raw_trials.json next to this script.

The search is deliberately broad. ClinicalTrials.gov ignores "+" and "-", so
"HER2-" matches any mention of HER2 and "HR+" matches any "HR". Some trials
that are not HR+/HER2- will therefore be included and need filtering later.
"luminal" is included because some trials use it instead of HR+ or ER+.

Run from the project folder: .venv/bin/python 04-pipeline-table/fetch_trials.py
"""
import json
from datetime import datetime, timezone
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

API_URL = "https://clinicaltrials.gov/api/v2/studies"
OUTPUT = Path(__file__).resolve().parent / "raw_trials.json"
CHECK_ID = "NCT06016738"  # a known ER+/HER2- trial that must be in the results
PAGE_SIZE = 200

CONDITION = "breast cancer"
RECEPTOR_POSITIVE = (
    '"hormone receptor positive" OR "HR positive" OR "HR+" OR '
    '"estrogen receptor positive" OR "ER positive" OR "ER+" OR "luminal"'
)
HER2_NEGATIVE = (
    '"HER2 negative" OR "HER2-" OR '
    '"human epidermal growth factor receptor 2 negative"'
)
SEARCH = {
    "query.cond": CONDITION,
    "query.term": f"({RECEPTOR_POSITIVE}) AND ({HER2_NEGATIVE})",
}


def make_session():
    """Return a session that retries dropped connections and busy responses."""
    retry = Retry(total=5, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=retry))
    return session


def fetch_all(session):
    """Follow nextPageToken to the last page. Return (reported total, studies)."""
    params = {**SEARCH, "pageSize": PAGE_SIZE, "countTotal": "true"}
    total, studies, page = None, [], 0
    while True:
        response = session.get(API_URL, params=params, timeout=60)
        response.raise_for_status()
        data = response.json()
        if total is None:
            total = data["totalCount"]
        studies.extend(data["studies"])
        page += 1
        print(f"page {page}: {len(studies)} of {total}", flush=True)
        token = data.get("nextPageToken")
        if not token:
            return total, studies
        params["pageToken"] = token


def main():
    total, studies = fetch_all(make_session())
    ids = {s["protocolSection"]["identificationModule"]["nctId"] for s in studies}

    result = {
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "search": SEARCH,
        "api_total": total,
        "studies": studies,
    }
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")

    print(f"\nTotal the API reports: {total}")
    print(f"Trials saved:          {len(studies)} ({len(ids)} unique)")
    print(f"{CHECK_ID} included:  {'yes' if CHECK_ID in ids else 'NO'}")
    if not total == len(studies) == len(ids):
        raise SystemExit("WARNING: the counts do not match. Run the script again.")


if __name__ == "__main__":
    main()
