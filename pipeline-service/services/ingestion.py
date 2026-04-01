import requests
from sqlalchemy.orm import Session
from models.customer import Customer
from datetime import datetime, date


FLASK_URL = "http://mock-server:5000"


def fetch_all_customers():
    """Fetch every customer from Flask, handling pagination automatically."""
    all_customers = []
    page = 1
    limit = 10  # fetch 10 at a time

    while True:
        response = requests.get(f"{FLASK_URL}/api/customers", params={"page": page, "limit": limit})
        response.raise_for_status()
        data = response.json()

        all_customers.extend(data["data"])

        # Stop when we've fetched everything
        if len(all_customers) >= data["total"]:
            break
        page += 1

    return all_customers


def parse_date(value):
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except Exception:
        return None


def parse_datetime(value):
    if not value:
        return None
    try:
        return datetime.fromisoformat(value)
    except Exception:
        return None


def upsert_customers(customers: list, db: Session) -> int:
    """Insert new customers or update existing ones (upsert)."""
    count = 0
    for record in customers:
        existing = db.query(Customer).filter_by(customer_id=record["customer_id"]).first()

        if existing:
            # Update all fields
            existing.first_name = record["first_name"]
            existing.last_name = record["last_name"]
            existing.email = record["email"]
            existing.phone = record.get("phone")
            existing.address = record.get("address")
            existing.date_of_birth = parse_date(record.get("date_of_birth"))
            existing.account_balance = record.get("account_balance")
            existing.created_at = parse_datetime(record.get("created_at"))
        else:
            # Insert new record
            new_customer = Customer(
                customer_id=record["customer_id"],
                first_name=record["first_name"],
                last_name=record["last_name"],
                email=record["email"],
                phone=record.get("phone"),
                address=record.get("address"),
                date_of_birth=parse_date(record.get("date_of_birth")),
                account_balance=record.get("account_balance"),
                created_at=parse_datetime(record.get("created_at")),
            )
            db.add(new_customer)
        count += 1

    db.commit()
    return count