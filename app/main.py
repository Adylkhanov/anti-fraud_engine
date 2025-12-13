from fastapi import FastAPI
from app.schemes import Transaction
from app.decision import decision_engine

app = FastAPI()

@app.post("/check")
def check_transaction(tx: Transaction):
    return decision_engine(tx)