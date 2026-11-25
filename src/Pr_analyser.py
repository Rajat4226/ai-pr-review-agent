
from src.pr_parser import parse_pr_url
from src.github_client import fetch_pr_files


def analyze_pull_request(pr_url: str) -> dict:
    """Fetch and summarize changed files from a GitHub PR."""

    # Step 1: Extract GitHub repository information.
    owner, repo, pr_number = parse_pr_url(pr_url)

    # Step 2: Fetch changed files using GitHub API.
    files = fetch_pr_files(owner, repo, pr_number)

    total_additions = 0
    total_deletions = 0
    file_details = []

    # Step 3: Process every changed file.
    for file in files:
        additions = file["additions"]
        deletions = file["deletions"]

        total_additions += additions
        total_deletions += deletions

        file_details.append({
            "filename": file["filename"],
            "status": file["status"],
            "additions": additions,
            "deletions": deletions,
            "patch": file.get("patch"),
        })

    # Step 4: Prepare a structured result.
    return {
        "repository": f"{owner}/{repo}",
        "pr_number": pr_number,
        "total_files": len(files),
        "total_additions": total_additions,
        "total_deletions": total_deletions,
        "files": file_details,
    }


if __name__ == "__main__":
    pr_url = input("Enter GitHub PR URL: ").strip()

    result = analyze_pull_request(pr_url)

    print("\n===== PR ANALYSIS REPORT =====")
    print("Repository:", result["repository"])
    print("PR Number:", result["pr_number"])
    print("Changed Files:", result["total_files"])
    print("Total Additions:", result["total_additions"])
    print("Total Deletions:", result["total_deletions"])

    print("\n===== FILE DETAILS =====")

    for file in result["files"]:
        print("\nFilename:", file["filename"])
        print("Status:", file["status"])
        print("Additions:", file["additions"])
        print("Deletions:", file["deletions"])
        print("Patch:", file["patch"] or "Not available")
        print("-" * 40)
