
from uuid import UUID

from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.schemas.customer import CustomerCreate


def create_customer(
    db: Session,
    customer_data: CustomerCreate
):
    customer = Customer(
        name=customer_data.name,
        email=str(customer_data.email)
    )

    db.add(customer)
    db.commit()
    db.refresh(customer)

    return customer


def get_customer(
    db: Session,
    customer_id: UUID
):
    return db.query(Customer).filter(
        Customer.id == customer_id
    ).first()


def get_all_customers(
    db: Session,
    skip: int = 0,
    limit: int = 50
):
    return (
        db.query(Customer)
        .order_by(Customer.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
