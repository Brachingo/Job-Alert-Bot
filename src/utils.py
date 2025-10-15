# load and save data

import json
from pathlib import Path

JOBS_FILE = Path("jobs_seen.json")

def load_previous_jobs():
    if JOBS_FILE.exists():
        return json.loads(JOBS_FILE.read_text())
    return []

def save_jobs(jobs):
    JOBS_FILE.write_text(json.dumps(jobs, indent=2))
