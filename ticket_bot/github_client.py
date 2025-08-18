import requests

class GitHubClient:
    def __init__(self, token, owner):
        self.token = token
        self.owner = owner
        self.headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github+json"
        }

    def get_open_issues(self, repo):
        url = f"https://api.github.com/repos/{self.owner}/{repo}/issues"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return [issue for issue in response.json() if "pull_request" not in issue]

    def create_comment(self, repo, issue_number, body):
        url = f"https://api.github.com/repos/{self.owner}/{repo}/issues/{issue_number}/comments"
        response = requests.post(url, headers=self.headers, json={"body": body})
        response.raise_for_status()
        return response.json()
