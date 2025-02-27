SELECT_COMPANIES = """
SELECT
    cik_str,
    ticker
FROM
    company_tickers
WHERE
    filing_date IS NULL
"""

RESPONSES_TABLE = """
CREATE TABLE IF NOT EXISTS responses (
    cik_str INTEGER PRIMARY KEY,
    imperative TEXT,
    risks TEXT,
    financial TEXT,
    people TEXT,
    swot TEXT
)
"""

UPDATE_FILINGS = """
UPDATE
    company_tickers
SET
    filing_date = %(filing_date)s
WHERE
    cik_str = %(cik_str)s;
"""

UPDATE_RESPONSES = """
INSERT INTO
    responses (
        cik_str,
        imperative,
        risks,
        financial,
        people,
        swot
    )
VALUES
    (
        %(cik_str)s,
        %(imperative)s,
        %(risks)s,
        %(financial)s,
        %(people)s,
        %(swot)s
    )
ON CONFLICT (cik_str) DO UPDATE SET
    imperative = %(imperative)s,
    risks = %(risks)s,
    financial = %(financial)s,
    people = %(people)s,
    swot = %(swot)s
"""
