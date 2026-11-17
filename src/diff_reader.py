from pathlib import Path


def read_diff(file_path: str) -> str:
    """Read a Git diff from a file."""

    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(
            f"Diff file not found: {file_path}"
        )

    return path.read_text(encoding="utf-8")



def analyze_diff(diff_text: str) -> dict:
    """Count added/deleted lines and identify changed files."""

    added_lines = 0
    deleted_lines = 0
    changed_files = []

    for line in diff_text.splitlines():

        if line.startswith("diff --git "):
            parts = line.split()
            if len(parts) >= 4:
                changed_files.append(parts[3][2:])

        elif line.startswith("+") and not line.startswith("+++"):
            added_lines += 1

        elif line.startswith("-") and not line.startswith("---"):
            deleted_lines += 1

    return {
        "added_lines": added_lines,
        "deleted_lines": deleted_lines,
        "changed_files": changed_files,
    }


if __name__ == "__main__":
    diff = read_diff("sample.diff")

    result = analyze_diff(diff)

    print("Diff Analysis:")
    print(result)