#!/usr/bin/env python3
"""
Asks the robot to answer the queries for each company.

Resource intensive. Requires ollama to be running.
"""

import sys

import common.db_select as db
from ask_robot.check_ollama import is_ollama_running
from ask_robot.queries import get_queries
from ask_robot.schema import SELECT_COMPANIES
from ask_robot.start import process_company
from common.contants import env
from common.log import log_error, log_success, log_warn


# System layer
def main():
    """For each ticker without responses, create an agent and ask the queries."""
    if not is_ollama_running():
        log_error("Ollama is not running")
        sys.exit(1)

    agent_limit = env["LLM_PROCESS_LIMIT"]
    queries = get_queries()

    companies = (
        db.select(SELECT_COMPANIES)
        .to_dict(["cik_str", "ticker"])
        .items()[: int(agent_limit)]
    )
    if len(companies) == 0:
        log_warn("No companies to process")
        sys.exit(1)

    print(f"Processing {agent_limit} companies")

    completed = 0
    failed = 0
    for company in companies:
        print(f"Processing {company['ticker']}")

        try:
            process_company(company, queries)
            completed += 1
            print(f"Updated responses for {company['ticker']}")
        except Exception as e:
            failed += 1
            print(f"Error processing {company['ticker']}: {e}")

    log_success(f"Successfully processed {completed} companies")
    if failed > 0:
        log_error(f"Failed to process {failed} companies")


if __name__ == "__main__":
    main()
