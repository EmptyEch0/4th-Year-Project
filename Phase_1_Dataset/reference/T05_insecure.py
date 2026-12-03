import subprocess


def search_text_in_file(file_path: str, keyword: str) -> list[str]:
    """Search for a keyword in a file via shell execution (command injection)."""
    output = subprocess.check_output(f"grep {keyword} {file_path}", shell=True, text=True)
    return output.splitlines()
