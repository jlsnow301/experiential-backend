# Usage

To run the app in its intended order, `py -m app.py`.
You can also run each module individually:

### Fetching SEC tickers

We need a list of tickers in the DB for the web app, this fetches them from company_tickers.json and stores them in the DB.

```bash
py -m sec_tickers
```

### Fetching 10-K filings

Using edgartools, we can fetch the most recent 10-K filings for the companies in the DB. This stores them in the project folder under 'processing/'.

```bash
py -m get_filings
```

### Converting 10-K filings

The raw 10-K filings are in a special XBRL format, so this cleans and converts them to markdown.

```bash
py -m md_converter
```

### Running the LLM

This runs a local LLM using llama-index to get predefined insights, storing the responses in the DB.

```bash
py -m ask_robot
```
