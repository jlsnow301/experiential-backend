import re

from bs4 import BeautifulSoup
from markdownify import markdownify as md

from common.path_utils import get_filing_date, get_ticker
from md_converter.replace import replace_characters
from md_converter.soup import cook_soup


# Company layer
def clean_sec_html(input_file: str, output_file: str, output_extension: str):
    """Clean and convert a SEC filing HTML file to a readable markdown file."""
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()

    ticker = get_ticker(input_file)
    date = get_filing_date(input_file)
    heading = f"SEC Filing {ticker} - {date}"

    soup = BeautifulSoup(
        "<html></html>",
        "lxml",
    )

    prepped = replace_characters(content)
    cooked = cook_soup(prepped)

    soup.html.append(cooked)

    processed = None
    if output_extension == ".html":
        head = soup.new_tag("head")
        title = soup.new_tag("title")
        title.string = heading

        # Add title to head
        head.append(title)
        # Insert head at the beginning of html
        soup.html.insert(0, head)

        processed = str(soup)
    elif output_extension == ".md":
        added_header = f"# {heading} \n\n"

        content = added_header + md(str(soup))
        # Cuts back on whitespace
        processed = re.sub(r"\n\s*\n+", "\n\n", content)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(processed)
