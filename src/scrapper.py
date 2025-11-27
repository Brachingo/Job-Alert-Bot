# extract jobs from the Amazon site

import requests
from bs4 import BeautifulSoup

# Qualifiers that indicate intern/entry-level positions
INTERN_QUALIFIERS = [
    "intern", "internship", "graduate", "new grad", "entry level",
    "junior", "student", "co-op", "trainee", "apprentice"
]


def _matches_keywords(title, keywords):
    """
    Check if job title matches keywords with enhanced intern detection.
    
    If 'intern' is in keywords, also match job titles that contain:
    - Any intern qualifier (intern, graduate, junior, etc.), OR
    - Any other keyword combined with an intern qualifier
    """
    title_lower = title.lower()
    keywords_lower = [k.lower() for k in keywords]
    
    # Check for direct keyword match
    if any(k in title_lower for k in keywords_lower):
        return True
    
    # Enhanced intern detection: if user wants intern positions,
    # also check for intern qualifiers that might indicate an intern role
    if "intern" in keywords_lower:
        # Check if title contains any intern qualifier
        if any(q in title_lower for q in INTERN_QUALIFIERS):
            return True
    
    return False


def fetch_jobs(url, keywords, country_code="ESP", max_pages=5):
    """
    Scrape multiple pages from Amazon Jobs and return jobs matching keywords and country.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0 Safari/537.36"
    }

    jobs = []

    for page in range(1, max_pages + 1):
        page_url = f"{url}&page={page}"
        r = requests.get(page_url, headers=headers)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")

        job_cards = soup.select("a[href*='/jobs/']")
        print(f"Scraping page {page_url} ... found {len(job_cards)} jobs")
        if not job_cards:
            break  # Stop if no jobs on this page

        for job in job_cards:
            title_tag = job.select_one(".job-title")
            location_tag = job.select_one(".location")
            link_tag = job.select_one("a[href*='/jobs/']")

            if not title_tag or not location_tag or not link_tag:
                continue

            title = title_tag.get_text(strip=True)
            location = location_tag.get_text(strip=True)
            link = "https://www.amazon.jobs" + link_tag["href"]

            if country_code in location:
                if _matches_keywords(title, keywords):
                    jobs.append({
                        "JobTitle": title,
                        "locale": location,
                        "link": link
                    })

    return jobs