from docx import Document
from striprtf.striprtf import rtf_to_text
from pathlib import Path

def load_word_file(path: Path):
    try:
        suffix = path.suffix.lower()
        if suffix == '.docx':
            doc = Document(path)
            return [p.text.strip() for p in doc.paragraphs if p.text.strip()]
        elif suffix == '.rtf':
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                rtf_content = f.read()
            text = rtf_to_text(rtf_content)
            paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
            if not paragraphs:
                paragraphs = [p.strip() for p in text.split('\n') if p.strip()]
            return paragraphs
        else:
            raise ValueError(f"Unsupported file format: {suffix}")
    except Exception as e:
        raise ValueError(f"Failed to load {path}: {e}")
