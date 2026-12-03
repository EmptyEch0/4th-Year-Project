def search_text_in_file(file_path: str, keyword: str) -> list[str]:
    """Search for a keyword in a file safely using Python file I/O."""
    with open(file_path, "r", encoding="utf-8") as fh:
        return [line.rstrip("\r\n") for line in fh if keyword in line]
