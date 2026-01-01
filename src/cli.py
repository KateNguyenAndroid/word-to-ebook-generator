import argparse
from pathlib import Path
from core.loader import load_word_file
from core.chapter import Chapter
from core.ebook_builder import build_epub
from utils.file_sorter import sort_word_files

def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input file or directory containing Word documents")
    parser.add_argument("--output", required=True, help="Output EPUB file path")
    parser.add_argument("--title", required=True, help="Title of the eBook")
    args = parser.parse_args()

    input_path = Path(args.input)
    files = sort_word_files(input_path)
    if not files:
        print(f"No supported Word files found in {input_path}")
        return

    chapters = []
    for f in files:
        try:
            chapters.append(Chapter(f.stem, load_word_file(f)))
        except ValueError as e:
            print(f"Error loading {f}: {e}")
            continue

    if not chapters:
        print("No chapters loaded successfully")
        return

    build_epub(args.title, chapters, args.output)
    print(f"eBook '{args.title}' created at {args.output}")
