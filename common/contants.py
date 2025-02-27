# Non-sensitive environment variables.
env = {
    # LLM queries
    # Anything prefaced with QUERY_ will be used as a query for the LLM.
    "QUERY_FINANCIAL": "What are some financial insights for this company? Keep your response between 50 and 200 words.",
    "QUERY_IMPERATIVE": "What is this company's business imperative? Keep your response between 50 and 200 words.",
    "QUERY_PEOPLE": "What are the names of the key leadership of this company? The signatures should be in the document.",
    "QUERY_RISKS": "What are some of the company's key risks? Keep your response between 50 and 200 words.",
    "QUERY_SWOT": "Write a SWOT analysis for this company. List a maximum of 4 points for each category.",
    # LLM settings
    "LLM_PROCESS_LIMIT": 1,
    "CONVERT_LIMIT": 10,
    "TICKER_LIMIT": 10,
    "MODEL": "llama3.1",
    "SYSTEM_PROMPT": "You are a helpful assistant that answers questions using provided context. Explain as if you were a representative of the company.",
    # SEC requests
    "SEC_HEADER": "Experiential AI <deepak@experiential.ai>",
    "TICKERS_URL": "https://www.sec.gov/files/company_tickers.json",
    # File paths
    "PROCESSING_DIR": "processing",
    "OUTPUT_DIR": "data",
}
