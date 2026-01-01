# Word to eBook Generator

All-in-one platform to generate eBooks from Word files with AI support.

## Supported Formats

- .docx (Microsoft Word 2007+) - Fully supported
- .rtf (Rich Text Format) - Fully supported

## Installation

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. For full format support, install system dependencies:
   - For .doc files: `sudo apt-get install antiword` (Linux) or equivalent
   - For .rtf files: `sudo apt-get install unrtf` (Linux) or equivalent
   - On Windows, textract may require additional tools.

## Usage

### CLI

```bash
python src/main.py --input /path/to/word/file/or/directory --output output.epub --title "My eBook"
```

### GUI

```bash
python src/app.py
```

### Web

```bash
python src/web/main.py
```
