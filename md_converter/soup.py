import re

from bs4 import BeautifulSoup, Tag

elements_to_remove = ["input", "button", "script", "style", "meta", "link", "img"]

# Remove SEC-specific attributes
attrs_to_remove = [
    "alt",
    "class",
    "href",
    "id",
    "onclick",
    "onload",
    "src",
    "style",
    "xmlns:ix",
    "xmlns:ixt",
    "xmlns:xbrli",
    "xmlns",
]

valid_empties = ["br", "hr"]


def is_empty_br(tag: Tag) -> bool:
    """Sometimes elements just contain <br/> tags"""
    if tag.string:
        return False

    children = tag.find_all("br", recursive=False)

    return len(children) != 0


def cook_soup(content: str) -> BeautifulSoup:
    """Parses the HTML content and removes unnecessary elements"""

    soup = BeautifulSoup(content, "html.parser")

    body = soup.body
    body.attrs = {}

    for tag in body.find_all():
        if tag.name is None:
            continue

        if tag.name in elements_to_remove:
            tag.decompose()
            continue

        # Check for SEC/EDGAR classes
        if tag.get("class") and any(
            re.match(r"(SEC|EDGAR)", cls) for cls in tag.get("class", [])
        ):
            tag.decompose()
            continue

        if tag.name.startswith("ix:"):
            if tag.string:
                tag.replace_with(tag.string)
            else:
                tag.decompose()
                continue

        if is_empty_br(tag):
            br = soup.new_tag("br")
            tag.replace_with(br)
            continue

        if tag.name == "a":
            tag.name = "span"
            tag.attrs = {}

        for attr in attrs_to_remove:
            if attr in tag.attrs:
                del tag[attr]

        # Remove empty tags (except for valid empty ones like <br> and <hr>)
        if tag.name not in valid_empties:
            # Check if tag has only whitespace or is effectively empty
            is_empty = (not tag.contents) or (
                len(tag.get_text(strip=True)) == 0 and not tag.find(valid_empties)
            )
            if is_empty:
                tag.decompose()

    return body
