from pathlib import Path

import psycopg as pg
from dotenv import dotenv_values

from ask_robot.schema import RESPONSES_TABLE, UPDATE_FILINGS, UPDATE_RESPONSES
from common.types import Company

parent_dir = Path(__file__).parent.parent
env = dotenv_values(parent_dir / ".env")


def upsert_responses(
    responses: dict[str, str], company: Company, filing_date: str
) -> None:
    """Upserts AI responses to the database for a single company."""

    database_url = env.get("DATABASE_URL")
    if not database_url:
        raise ValueError("DATABASE_URL environment variable is not set")

    try:
        with pg.connect(database_url) as conn:
            with conn.cursor() as cur:
                cur.execute(RESPONSES_TABLE)
                cur.execute(
                    UPDATE_FILINGS,
                    params={
                        "cik_str": company["cik_str"],
                        "filing_date": filing_date,
                    },
                )
                cur.execute(
                    UPDATE_RESPONSES,
                    params={
                        "cik_str": company["cik_str"],
                        "imperative": responses["imperative"],
                        "risks": responses["risks"],
                        "financial": responses["financial"],
                        "people": responses["people"],
                        "swot": responses["swot"],
                    },
                )
                conn.commit()
    except pg.Error as e:
        raise Exception(f"Error upserting responses to database: {str(e)}")
    finally:
        conn.close()
