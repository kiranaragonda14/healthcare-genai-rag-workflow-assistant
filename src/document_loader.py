from pathlib import Path


def load_text_file(file_path: str) -> str:
    """
    Loads text content from a given file path.

    Why this is used:
    In a RAG project, the first step is document loading.
    We need to read policy/SOP documents before searching and answering.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return path.read_text(encoding="utf-8")