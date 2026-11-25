
from urllib.parse import urlparse


def parse_pr_url(pr_url: str) -> tuple[str, str, int]:
    """Extract owner, repository and PR number from a GitHub URL."""

    parsed = urlparse(pr_url)

    # Only allow standard HTTPS GitHub URLs.
    if (
        parsed.scheme != "https"
        or parsed.netloc != "github.com"
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError("Invalid GitHub PR URL")

    # Example: /pallets/flask/pull/123
    parts = parsed.path.strip("/").split("/")

    if (
        len(parts) != 4
        or not parts[0]
        or not parts[1]
        or parts[2] != "pull"
        or not parts[3].isdigit()
        or int(parts[3]) < 1
    ):
        raise ValueError("Invalid pull request URL format")

    owner = parts[0]
    repo = parts[1]
    pr_number = int(parts[3])

    return owner, repo, pr_number


if __name__ == "__main__":
    url = "https://github.com/pallets/flask/pull/123"

    owner, repo, pr_number = parse_pr_url(url)

    print("Owner:", owner)
    print("Repository:", repo)
    print("PR Number:", pr_number)
