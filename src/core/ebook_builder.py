from ebooklib import epub

def build_epub(title, chapters, output):
    book = epub.EpubBook()
    book.set_title(title)
    book.set_language("vi")

    items = []
    for i, ch in enumerate(chapters):
        c = epub.EpubHtml(
            title=ch.title,
            file_name=f"ch_{i+1}.xhtml",
            content=ch.to_html()
        )
        book.add_item(c)
        items.append(c)

    book.toc = items
    book.spine = ["nav"] + items
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    epub.write_epub(output, book)
