def format_company_name(name: str) -> str:
    """Sometimes the names are all caps. Lowercases the company name and leaves the first letters of each word capitalized."""
    return " ".join(word.capitalize() for word in name.lower().split())
