import re


def slugify(text):
    """Join a title's words with single dashes and lowercase the result."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    return "-".join(words).lower()
