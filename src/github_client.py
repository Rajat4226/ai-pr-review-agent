
import requests
import base64
from urllib.parse import quote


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

"""Function for fetching the metadat from yhe github repo."""
def fetch_pr_metadata(
    owner: str,
    repo: str,
    pr_number: int
) -> dict:

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repo}/pulls/{pr_number}"
    )

    response = requests.get(
        url,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    head_repo = data["head"]["repo"]

    return {
        "title": data["title"],
        "description": data.get("body") or "",
        "state": data["state"],
        "base_branch": data["base"]["ref"],
        "base_sha": data["base"]["sha"],
        "head_branch": data["head"]["ref"],
        "head_sha": data["head"]["sha"],
        "head_repository": (
            head_repo["full_name"]
            if head_repo else None
        ),
        "changed_files": data["changed_files"]
    }


def fetch_file_content(
    owner: str,
    repo: str,
    file_path: str,
    ref: str
) -> str:
    """Function for fetching the full code file from the github repo."""
    if (
        not file_path
        or file_path.startswith("/")
        or "\\" in file_path
        or ".." in file_path.split("/")
    ):
        raise ValueError("Invalid file path")

    encoded_path = quote(file_path, safe="/")

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repo}/contents/{encoded_path}"
    )

    response = requests.get(
        url,
        params={"ref": ref},
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    if not isinstance(data, dict):
        raise ValueError("Expected a file, not a directory")

    if data.get("type") != "file":
        raise ValueError("Requested path is not a file")

    if data.get("size", 0) > 20000:
        raise ValueError("File exceeds review size limit")

    if data.get("encoding") != "base64":
        raise ValueError("Unsupported file encoding")

    encoded_content = data["content"]

    decoded_content = base64.b64decode(
        encoded_content
    ).decode("utf-8")

    return decoded_content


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



