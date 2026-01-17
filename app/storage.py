from collections import defaultdict
from datetime import datetime, timedelta

USER_TRANSACTIONS = defaultdict(list)

def save_transaction(user_id: str, timestamp: datetime):
    USER_TRANSACTIONS[user_id].append(timestamp)

def count_last_minute(user_id: str, now: datetime) -> int:
    return count_last_minutes(user_id, now, minutes=1)


def count_last_minutes(user_id: str, now: datetime, minutes: int) -> int:
    window_start = now - timedelta(minutes=minutes)
    return len([
        ts for ts in USER_TRANSACTIONS[user_id]
        if ts >= window_start
    ])

def clear_storage():
    USER_TRANSACTIONS.clear()
