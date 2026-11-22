
from unittest.mock import Mock, patch

from src.github_client import fetch_pr_files


def test_fetch_pr_files_success():
    # Step 1: A fake GitHub API response
    fake_files = [
        {
            "filename": "orders.py",
            "additions": 5,
            "deletions": 2,
            "patch": "@@ -1,2 +1,5 @@"
        }
    ]

    # Step 2: Create a fake HTTP response object
    fake_response = Mock()
    fake_response.status_code = 200
    fake_response.json.return_value = fake_files

    # Step 3: Replace real requests.get temporarily
    with patch(
        "src.github_client.requests.get",
        return_value=fake_response
    ) as mock_get:

        result = fetch_pr_files(
            owner="demo",
            repo="test-repo",
            pr_number=1
        )

    # Step 4: Verify the returned data
    assert result == fake_files
    assert result[0]["filename"] == "orders.py"
    assert result[0]["additions"] == 5

    # Verify that one HTTP call was made
    mock_get.assert_called_once()
