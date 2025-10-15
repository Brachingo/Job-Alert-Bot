# 🤖 AI Job Alert Bot

An intelligent automation agent that monitors job listings on a specific website and **sends an email notification** whenever new or updated job postings appear.  
Built with Python, this bot combines simple web scraping, change detection, and notification logic — and can easily be extended with AI to rank or summarize job descriptions.

---

## 🚀 Features

- 🔍 Automatically scrapes job postings from a target site (e.g., company career page)
- ⚡ Detects when new or modified jobs appear
- 📧 Sends an email alert with job titles and links
- 🧠 Can be extended with AI to summarize or match jobs to your skills
- 🔁 Runs automatically on a schedule (via cron, GitHub Actions, or any scheduler)

---

## 🧩 How It Works

1. **Scrape the site** → The agent uses `requests` and `BeautifulSoup` to collect job data (titles, links, etc.).
2. **Compare** → It compares the new results with a local record (`jobs_seen.json`).
3. **Detect changes** → If new jobs are found, they’re added to the local database.
4. **Notify** → The bot sends you an email listing the new jobs found.
5. **Repeat** → You can schedule the script to run automatically every few hours.

---

## 🛠️ Tech Stack

- **Language:** Python 3.x  
- **Libraries:**  
  - `requests` — for web requests  
  - `beautifulsoup4` — for HTML parsing  
  - `smtplib` — for email notifications  
  - `json` — to store previously seen jobs  

---

## ⚙️ Setup

### 1. Clone the repository
```bash
git clone https://github.com/Brachingo/AI-Agent.git
cd AI-Agent
