import os

import chromadb

from ask_robot.agent import create_query_engine
from common.path_utils import get_filing_date
from common.types import Company

# Set up Chroma
chroma_client = chromadb.Client()


# Company layer
def process_company(company: Company, queries: dict[str, str]):
    """Processes a company and asks the queries."""

    ticker = company["ticker"]

    # Find files in the data directory that start with the ticker
    files = [
        os.path.join("data", f) for f in os.listdir("data") if f.startswith(ticker)
    ]
    if len(files) == 0:
        raise ValueError(f"No files found for {ticker}")

    filing_date = get_filing_date(files[0])
    if not filing_date:
        raise ValueError(f"No filing date found for {ticker}. Check the file name")

    print(f"Found {len(files)} files for {ticker}. Ex: {files[0]}")

    print("Warming up LLM...")
    query_engine = create_query_engine(ticker, files, chroma_client)

    responses = {}
    for query_key, query in queries.items():
        print(f"Q: {query}")

        response = query_engine.query(query)

        string = str(response)

        if string.lower().startswith("i'm sorry"):
            print(f"{ticker}: Failed to answer {query}")
            continue

        responses[query_key] = string

    chroma_client.delete_collection(ticker)

    if len(responses.items()) != len(queries.items()):
        print(f"Missing responses for {ticker}")
        return

    for resp in responses.items():
        print(f"{resp[0]}: {resp[1]}")
    # upsert_responses(responses, company, filing_date)
