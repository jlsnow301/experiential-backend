import os

import edgar as ed

from common.types import Company
from get_filings.utils import is_outdated


# Company layer
def process_company(company: Company, data_dir: str) -> int | None:
    """Process a company and save the first filing to a file in data_dir"""
    print(f"Fetching filings for {company['ticker']}")

    co = ed.Company(company["cik_str"])
    filings = co.get_filings(form="10-K")

    recent = filings[0]

    our_date = company["filing_date"]
    if our_date and not is_outdated(our_date, recent.filing_date):
        print(f"{company['ticker']} is up to date")
        return

    # Filename format: <ticker>_<year>_<form>.htm
    filename = f"{company['ticker']}_{recent.form}_{recent.filing_date}.htm"

    # Save the first filing to a file in data
    with open(os.path.join(data_dir, filename), "w") as f:
        f.write(recent.html())

    print(f"Added {company['ticker']} filing")

    return company["cik_str"]
