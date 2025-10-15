from src.scrapper import fetch_jobs
URL  ='https://www.amazon.jobs/es/search?country=ESP'
KEYWORDS = ["machine learning", "data", "engineer", "AI", "intern", "Manager"]

jobs = fetch_jobs(URL, KEYWORDS, max_pages=2)  # test first 2 pages
print(f"Found {len(jobs)} jobs in Spain matching your keywords:")

for job in jobs:
    print(job["JobTitle"], "-", job["locale"], "-", job["link"])