import random
import csv
from datetime import datetime, timedelta
from uuid import uuid4

random.seed(42)

N_USERS = 300
N_TRANSACTIONS = 5000
FRAUD_USER_RATIO = 0.2

users = []
for i in range(N_USERS):
    users.append({
        "user_id": f"user_{i}",
        "is_fraud": random.random() < FRAUD_USER_RATIO
    })

rows = []
start_time = datetime.now()

for _ in range(N_TRANSACTIONS):
    user = random.choice(users)

    if user["is_fraud"]:
        amount = random.uniform(30_000, 200_000)
        tx_count_1m = random.randint(3, 8)
        label = 1
    else:
        amount = random.uniform(100, 20_000)
        tx_count_1m = random.choice([1, 1, 2])
        label = 0

    timestamp = start_time + timedelta(
        seconds=random.randint(0, 60 * 60)
    )

    rows.append([
        str(uuid4()),
        user["user_id"],
        timestamp.isoformat(),
        round(amount, 2),
        tx_count_1m,
        label
    ])

with open("data/transactions.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "transaction_id",
        "user_id",
        "timestamp",
        "amount",
        "tx_count_1m",
        "label"
    ])
    writer.writerows(rows)

print(f"Generated {len(rows)} transactions")