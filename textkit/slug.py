import re


def slugify(text):
    """Turn a title into a URL slug: its words joined by single dashes, lowercased."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    return "-".join(words).lower()
