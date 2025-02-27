from pathlib import Path


def get_ticker(file_path: str | Path) -> str:
    """Get the ticker from the file path."""
    path = Path(file_path)

    return path.name.split("_")[0].split(".")[0]


def get_filing_date(file_path: str | Path) -> str:
    """Get the filing date from the file path."""
    path = Path(file_path)

    return path.name.split("_")[2].split(".")[0]
