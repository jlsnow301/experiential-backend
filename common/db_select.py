from pathlib import Path
from typing import Any, List, Tuple

import psycopg as pg
from dotenv import dotenv_values

parent_dir = Path(__file__).parent.parent
env = dotenv_values(parent_dir / ".env")


class QueryResult:
    """Normally select results in a list of tuples. This allows for more
    flexible querying and conversion to other data structures"""

    def __init__(self, results: List[Tuple]):
        self.results = results

    def to_dict(self, keys: List[str]) -> "QueryResult":
        """Convert tuples to dictionaries using provided keys"""
        if len(self.results) == 0:
            raise ValueError("No results found")

        if len(self.results[0]) != len(keys):
            raise ValueError("Number of rows and keys must be the same")

        self.results = [dict(zip(keys, row)) for row in self.results]
        return self

    def items(self) -> List[Any]:
        """Get the final results"""
        return self.results


def select(schema: str) -> QueryResult:
    """Generic select wrapper"""

    database_url = env.get("DATABASE_URL")
    if not database_url:
        raise ValueError("DATABASE_URL environment variable is not set")

    try:
        with pg.connect(database_url) as conn:
            with conn.cursor() as cur:
                cur.execute(schema)
                results = cur.fetchall()
                return QueryResult(results)

    except pg.Error as e:
        raise Exception(f"Error fetching tickers from database: {str(e)}")
    finally:
        conn.close()
