#!/usr/bin/env python3
"""
Fetches company tickers from SEC and inserts them into the database.
"""

from typing import Dict

import requests

from common.contants import env
from common.types import Company
from sec_tickers.insert import insert_companies
from sec_tickers.utils import format_company_name


# System layer
def main():
    sec_header = env["SEC_HEADER"]

    # Add headers to avoid 403 errors
    headers = {"User-Agent": sec_header}

    # SEC endpoint for company tickers
    tickers_url = env["TICKERS_URL"]

    response = requests.get(tickers_url, headers=headers)
    response.raise_for_status()

    # Parse JSON response
    data: Dict[str, Company] = response.json()

    # Format entries for database storage
    formatted_companies: list[Company] = []

    fetch_limit = env["TICKER_LIMIT"]

    print(f"Fetching with limit: {fetch_limit}")

    for idx, company_data in list(data.items())[: int(fetch_limit)]:
        company_info: Company = {
            "cik_str": int(company_data["cik_str"]),
            "title": format_company_name(company_data["title"]),
            "ticker": company_data["ticker"],
        }
        formatted_companies.append(company_info)

    insert_companies(formatted_companies)


if __name__ == "__main__":
    main()
