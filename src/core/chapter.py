class Chapter:
    def __init__(self, title, paragraphs):
        self.title = title
        self.paragraphs = paragraphs

    def to_html(self):
        body = "".join(f"<p>{p}</p>" for p in self.paragraphs)
        return f"<h1>{self.title}</h1>{body}"
