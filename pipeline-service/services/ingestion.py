import requests
from models.customer import Customer

FLASK_URL = "http://mock-server:5000/api/customers"

def ingest_data(db):
    page = 1
    total = 0

    while True:
        res = requests.get(f"{FLASK_URL}?page={page}&limit=10")
        customers = res.json()["data"]

        if not customers:
            break

        for c in customers:
            db.merge(Customer(**c))
            total += 1

        db.commit()
        page += 1

    return total
