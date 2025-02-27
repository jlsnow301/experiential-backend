from pathlib import Path

import psycopg as pg
from dotenv import dotenv_values

from common.log import log_error, log_success
from common.types import Company
from sec_tickers.schema import COMPANY_TICKER_TABLE, INSERT_COMPANY

parent_dir = Path(__file__).parent.parent
env = dotenv_values(parent_dir / ".env")


def insert_companies(companies: list[Company]) -> None:
    """Inserts companies into PostgreSQL database."""

    database_url = env.get("DATABASE_URL")
    if not database_url:
        raise ValueError("DATABASE_URL environment variable is not set")

    try:
        with pg.connect(database_url) as conn:
            with conn.cursor() as cur:
                cur.execute(COMPANY_TICKER_TABLE)
                for company in companies:
                    cur.execute(INSERT_COMPANY, company)
                conn.commit()
                log_success(f"Successfully inserted/updated {len(companies)} companies")
    except pg.Error as e:
        log_error(f"Database error: {e}")
    finally:
        conn.close()
