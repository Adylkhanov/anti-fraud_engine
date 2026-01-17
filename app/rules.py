from app.storage import count_last_minute, count_last_minutes


def high_amount_rule(tx):
    if tx.amount > 100_000:
        return "BLOCK", "amount_too_high"
    if tx.amount > 50_000:
        return "REVIEW", "suspicious_amount"
    return None, None


def frequency_rule(tx):
    tx_count = count_last_minute(tx.user_id, tx.timestamp)

    if tx_count >= 3:
        return "BLOCK", "high_velocity"

    return None, None


def burst_activity_rule(tx):
    tx_count = count_last_minutes(tx.user_id, tx.timestamp, minutes=10)

    if tx_count >= 15:
        return "REVIEW", "burst_activity"

    return None, None
