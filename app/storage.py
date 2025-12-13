from collections import defaultdict
from datetime import datetime, timedelta

USER_TRANSACTIONS = defaultdict(list)

def save_transaction(user_id: str, timestamp: datetime):
    USER_TRANSACTIONS[user_id].append(timestamp)

def count_last_minute(user_id: str, now: datetime) -> int:
    one_minute_ago = now - timedelta(minutes=1)
    return len([
        ts for ts in USER_TRANSACTIONS[user_id]
        if ts >= one_minute_ago
    ])

def clear_storage():
    USER_TRANSACTIONS.clear()