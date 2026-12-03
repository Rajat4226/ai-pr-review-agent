
from langchain_core.tools import tool

from src.github_client import (
    fetch_pr_metadata,
    fetch_file_content
)


def create_github_tools(
    owner: str,
    repo: str,
    pr_number: int
):

    metadata = fetch_pr_metadata(
        owner,
        repo,
        pr_number
    )

    head_sha = metadata["head_sha"]
    head_repository = metadata["head_repository"]

    @tool
    def get_pr_metadata() -> dict:
        """Get the current PR title, description
        and information about the proposed changes."""

        return metadata

    @tool
    def get_file_content(file_path: str) -> str:
        """Retrieve a Python source file from the
        current PR head commit using its
        repository-relative file path."""

        if not file_path.endswith(".py"):
            return "Only Python files are supported."

        if not head_repository:
            return "Head repository is unavailable."

        head_owner, head_repo = head_repository.split("/")

        return fetch_file_content(
            owner=head_owner,
            repo=head_repo,
            file_path=file_path,
            ref=head_sha
        )

    return [
        get_pr_metadata,
        get_file_content
    ]
