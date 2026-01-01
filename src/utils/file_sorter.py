import platform
from pathlib import Path

WORD_EXTENSIONS = {'.docx', '.rtf'}

# Note: .doc, .odt, .docm require additional tools not reliably available

def sort_word_files(path: Path):
    if path.is_file():
        if path.suffix.lower() in WORD_EXTENSIONS:
            return [path]
        else:
            return []
    elif path.is_dir():
        files = []
        for ext in WORD_EXTENSIONS:
            files.extend(path.glob(f"*{ext}"))
        return sorted(files)
    else:
        return []
