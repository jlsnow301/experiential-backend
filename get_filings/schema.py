SELECT_COMPANIES = """
SELECT
    cik_str,
    ticker,
    filing_date
FROM
    company_tickers
"""

FLAG_COMPANIES = """
UPDATE
    company_tickers
SET
    filing_date = NULL
WHERE
    cik_str = ANY(%s)
"""
