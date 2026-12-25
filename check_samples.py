"""Validate the workshop sample relationships without any cloud connections."""
import json
import math
from pathlib import Path

DATA = Path(__file__).resolve().parent / "challenge-0" / "data"


def index_by(records, key):
    index = {}
    for record in records:
        identifier = record[key]
        if not identifier or identifier in index:
            raise ValueError(f"Missing or duplicate {key}")
        index[identifier] = record
    if not index:
        raise ValueError(f"No records for {key}")
    return index


def main():
    customers = index_by(json.loads((DATA / "customers.json").read_bytes()), "customer_id")
    transactions = index_by(json.loads((DATA / "transactions.json").read_bytes()), "transaction_id")
    predictions = json.loads((DATA / "ml_predictions.json").read_bytes())
    documents = (DATA / "regulations.jsonl").read_text(encoding="utf-8").splitlines()
    sections = [json.loads(line) for line in documents if line.strip()]
    if not sections or any(not item.get("text", "").strip() for item in sections):
        raise ValueError("One or more regulatory sections are empty")
    if predictions.keys() != transactions.keys():
        raise ValueError("The transaction and prediction identifiers differ")
    for key, row in transactions.items():
        if row["customer_id"] not in customers:
            raise ValueError("Transaction references an unknown customer")
        if not math.isfinite(predictions[key]):
            raise ValueError("Invalid prediction")
    print(f"{len(customers)} customers | {len(transactions)} transactions | "
          f"{len(predictions)} predictions | {len(sections)} regulatory sections")


if __name__ == "__main__":
    main()
