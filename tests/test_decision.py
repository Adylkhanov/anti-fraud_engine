from datetime import datetime
from app.schemes import Transaction
from app.decision import decision_engine
from app.storage import clear_storage


def test_allow_transaction():
    clear_storage()

    tx = Transaction(
        transaction_id="tx1",
        user_id="user1",
        amount=1000,
        timestamp=datetime.now()
    )

    decision, reason= decision_engine(tx)

    assert decision == "ALLOW"
    assert reason is None


def test_review_transaction():
    clear_storage()

    tx = Transaction(
        transaction_id="tx2",
        user_id="user2",
        amount=60_000,
        timestamp=datetime.now()
    )

    decision, reason = decision_engine(tx)

    assert decision == "REVIEW"
    assert reason == "suspicious_amount"

def test_block_high_amount():
    clear_storage()

    tx = Transaction(
        transaction_id="tx3",
        user_id="user3",
        amount=200_000,
        timestamp=datetime.now()
    )

    decision, reason = decision_engine(tx)

    assert decision == "BLOCK"
    assert reason == "amount_too_high"


def test_block_velocity():
    clear_storage()
    now = datetime.now()

    tx = Transaction(
        transaction_id="tx",
        user_id="user4",
        amount=1000,
        timestamp=now
    )

   
    for _ in range(3):
        decision, _ = decision_engine(tx)
        assert decision == "ALLOW"

    
    decision, reason = decision_engine(tx)

    assert decision == "BLOCK"
    assert reason == "high_velocity"