# Main script to control the workflow

from scrapper import fetch_jobs
from utils import load_previous_jobs, save_jobs
from notifier import send_email

URL = "https://example.com/jobs"  # Replace this with the real URL
KEYWORDS = ["machine learning", "data scientist", "AI", "intern"]

def main():
    previous = load_previous_jobs()
    current = fetch_jobs(URL, KEYWORDS)

    new_jobs = [j for j in current if j not in previous]

    if new_jobs:
        send_email(new_jobs)
        save_jobs(current)
    else:
        print("No new jobs found.")

if __name__ == "__main__":
    main()
