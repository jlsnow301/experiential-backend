import html
import re

replacement_map = {
    "â€™": "'",  # Single quote
    "â€œ": '"',  # Opening double quote
    "â€": '"',  # Closing double quote
    "â€¦": "…",  # Ellipsis
    "â€˜": "'",  # Opening single quote
    "â„¢": "™",  # Trademark symbol
    "â€¢": "•",  # Bullet point
}


def replace_characters(text: str) -> str:
    """Strip unreadable characters from the text"""

    for char, replacement in replacement_map.items():
        text = text.replace(char, replacement)

    unescaped = html.unescape(text)
    # Some companies leave in egregious spacing
    unspaced = re.sub(r"([ \xa0]{2})", "<br/>", unescaped)

    return unspaced
