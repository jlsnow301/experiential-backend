from pathlib import Path

import psycopg as pg
from dotenv import dotenv_values

from get_filings.schema import FLAG_COMPANIES

parent_dir = Path(__file__).parent.parent
env = dotenv_values(parent_dir / ".env")


def prune_filings(ciks: list[int]):
    """Nulls all the filing dates for the given CIKs."""

    database_url = env.get("DATABASE_URL")
    if not database_url:
        raise ValueError("DATABASE_URL environment variable is not set")

    try:
        with pg.connect(database_url) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    FLAG_COMPANIES,
                    (ciks,),
                )
                conn.commit()
    except pg.Error as e:
        raise Exception(f"Error upserting responses to database: {str(e)}")
    finally:
        conn.close()
