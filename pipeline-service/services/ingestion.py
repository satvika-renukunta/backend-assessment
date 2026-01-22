import requests
from sqlalchemy.orm import Session
from models.customer import Customer
from datetime import datetime

FLASK_URL = "http://mock-server:5000/api/customers"

def ingest_data(db: Session):
    page = 1
    limit = 10
    total_processed = 0

    while True:
        response = requests.get(FLASK_URL, params={"page": page, "limit": limit})
        data = response.json()

        customers = data["data"]
        if not customers:
            break

        for c in customers:
            existing = db.get(Customer, c["customer_id"])

            if existing:
                for key, value in c.items():
                    setattr(existing, key, value)
            else:
                customer = Customer(
                    customer_id=c["customer_id"],
                    first_name=c["first_name"],
                    last_name=c["last_name"],
                    email=c["email"],
                    phone=c["phone"],
                    address=c["address"],
                    date_of_birth=c["date_of_birth"],
                    account_balance=c["account_balance"],
                    created_at=datetime.fromisoformat(c["created_at"])
                )
                db.add(customer)

            total_processed += 1

        db.commit()
        page += 1

    return total_processed
