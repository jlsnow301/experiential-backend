#!/usr/bin/env python3
"""
Fetches all filings from SEC where the company's filing date is null or out of date.

Usage:
    python3 get_filings.py [--prune]

Arguments:
    --prune: If a newer filing is found, null the company's "filing_date" in the db.
"""

import argparse
import os
import sys
import time

import edgar as ed

import common.db_select as db
from common.contants import env
from common.log import log_info, log_success, log_warn
from get_filings.prune import prune_filings
from get_filings.schema import SELECT_COMPANIES
from get_filings.start import process_company


# System layer
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--prune",
        action="store_true",
        default=False,
        help="Prune filings after processing",
    )
    args = parser.parse_args()

    data_dir = "processing"
    os.makedirs(data_dir, exist_ok=True)

    sec_header = env["SEC_HEADER"]

    ed.set_identity(sec_header)

    print("Fetching companies")
    companies = (
        db.select(SELECT_COMPANIES)
        .to_dict(["cik_str", "ticker", "filing_date"])
        .items()
    )

    if len(companies) == 0:
        log_warn("No companies found.")
        sys.exit(1)

    print(f"Found {len(companies)} companies.")

    # Array of CIKs.
    overall = []
    to_reprocess = []

    for company in companies:
        has_filing = process_company(company, data_dir)
        if not has_filing:
            time.sleep(1)
            continue

        overall.append(has_filing)
        # The company has a more recent filing than the db.
        if company["filing_date"] is not None:
            to_reprocess.append(has_filing)

        # SEC rate limits.
        time.sleep(1)

    log_info(f"Overall, {len(overall)} companies need processed.")
    log_info(
        f"There are {len(to_reprocess)} companies with newer filings than stated in the db."
    )
    if not args.prune:
        log_success("Exiting without pruning db.")
        sys.exit(0)

    # Flags companies with out of date responses.
    if len(to_reprocess) == 0:
        log_success("Exiting, no companies to prune.")
        sys.exit(0)

    print(f"Flagging {len(to_reprocess)} companies for reprocessing via --prune.")
    prune_filings(to_reprocess)
    log_success("Successfully pruned db.")


if __name__ == "__main__":
    main()
