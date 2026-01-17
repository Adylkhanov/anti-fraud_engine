from app.rules import high_amount_rule, frequency_rule, burst_activity_rule
from app.storage import save_transaction


def decision_engine(tx):
    rules = [high_amount_rule,
              frequency_rule,
              burst_activity_rule,
              ]

    for rule in rules:
        decision, reason = rule(tx)
        if decision:
            save_transaction(tx.user_id, tx.timestamp)
            return decision, reason
        
    save_transaction(tx.user_id, tx.timestamp)
    return "ALLOW", None
