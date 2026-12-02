import re


def slugify(text):
    """Turn a title into a URL slug: its words lowercased and joined by single dashes."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    return "-".join(words).lower()
