import os
from dotenv import load_dotenv
from github_client import GitHubClient
from datetime import datetime

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")
OWNER = os.getenv("GITHUB_OWNER")
REPO = os.getenv("GITHUB_REPO")

gh = GitHubClient(TOKEN, OWNER)

# Simple mapping of ticket types to templates
TICKET_TEMPLATES = {
    "password reset": "templates/password_reset.md",
    "access request": "templates/access_request.md",
    "general": "templates/general_ticket.md"
}

LOG_FILE = "logs/responses.log"

def read_template(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def log_response(issue_number, response):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | Issue #{issue_number} | Response: {response}\n")

def determine_ticket_type(title):
    title_lower = title.lower()
    if "password" in title_lower:
        return "password reset"
    elif "access" in title_lower:
        return "access request"
    else:
        return "general"

def main():
    issues = gh.get_open_issues(REPO)
    for issue in issues:
        ticket_type = determine_ticket_type(issue["title"])
        template_path = TICKET_TEMPLATES.get(ticket_type)
        response_text = read_template(template_path)
        gh.create_comment(REPO, issue["number"], response_text)
        log_response(issue["number"], response_text)
        print(f"✅ Responded to Issue #{issue['number']} ({issue['title']})")

if __name__ == "__main__":
    main()
