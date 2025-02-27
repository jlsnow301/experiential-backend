COMPANY_TICKER_TABLE = """
CREATE TABLE IF NOT EXISTS company_tickers (
    cik_str INTEGER PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    ticker VARCHAR(10) NOT NULL,
    filing_date VARCHAR(10)
)
"""

INSERT_COMPANY = """
INSERT INTO company_tickers (
    cik_str,
    title,
    ticker
)
VALUES (
    %(cik_str)s,
    %(title)s,
    %(ticker)s
)
ON CONFLICT (cik_str)
DO NOTHING
"""
