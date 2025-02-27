from datetime import date


def is_outdated(our_date: str, their_date: date) -> bool:
    """Check if our date is older than the given date"""

    try:
        our_datetime = date.fromisoformat(our_date)

        return our_datetime < their_date
    except ValueError:
        raise ValueError(f"Invalid date format. Expected YYYY-MM-DD, got: {our_date}")
