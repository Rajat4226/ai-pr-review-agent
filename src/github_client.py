
import requests


def fetch_pr_files(owner: str, repo: str, pr_number: int) -> list:
    """Fetch changed files from a public GitHub pull request."""

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repo}/pulls/{pr_number}/files"
    )

    response = requests.get(
        url,
        headers={"Accept": "application/vnd.github+json"},
        params={"per_page": 100},
        timeout=10,
    )

    response.raise_for_status()

    return response.json()


if __name__ == "__main__":
    files = fetch_pr_files(
         owner="pallets",
         repo="flask",
         pr_number=6168
    )

    for file in files:
        print("Filename:", file["filename"])
        print("Additions:", file["additions"])
        print("Deletions:", file["deletions"])
        print("Patch:", file.get("patch", "Not available"))
        print("-" * 40)
