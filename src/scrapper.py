# extract jobs from the Amazon site

import requests
from bs4 import BeautifulSoup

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
                if any(k.lower() in title.lower() for k in keywords):
                    jobs.append({
                        "JobTitle": title,
                        "locale": location,
                        "link": link
                    })

    return jobs