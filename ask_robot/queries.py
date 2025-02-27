from common.contants import env


def get_queries() -> dict[str, str]:
    """Get the queries from the environment variables and return as a dictionary."""

    queries = {}
    for env_key, output_key in env.items():
        if not env_key.startswith("QUERY_"):
            continue

        # lowercase and remove QUERY_ prefix
        query_key = env_key.replace("QUERY_", "").lower()
        queries[query_key] = env[env_key]

    if len(queries) == 0:
        raise ValueError("No queries found")

    return queries
