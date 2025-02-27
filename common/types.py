from typing import TypedDict


class Company(TypedDict):
    """A company with a CIK, ticker, and filing date"""

    cik_str: str
    ticker: str
    filing_date: str
