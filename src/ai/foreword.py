from .prompts import FOREWORD_PROMPT

def generate_foreword(chapters, ai):
    content = "\n".join(chapters)
    return ai.generate(FOREWORD_PROMPT.format(content=content[:8000]))
