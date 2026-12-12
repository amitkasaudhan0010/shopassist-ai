
from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
    Query
)

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db

from app.schemas.customer import (
    CustomerCreate,
    CustomerRead
)

from app.services.customer_service import (
    create_customer,
    get_customer,
    get_all_customers
)


router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


@router.post(
    "",
    response_model=CustomerRead,
    status_code=status.HTTP_201_CREATED
)
def create_customer_endpoint(
    customer_data: CustomerCreate,
    db: Session = Depends(get_db)
):

    try:
        return create_customer(db, customer_data)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="A customer with this email already exists"
        )


@router.get(
    "",
    response_model=list[CustomerRead]
)
def list_customers(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=100),
    db: Session = Depends(get_db)
):

    return get_all_customers(
        db,
        skip=skip,
        limit=limit
    )


@router.get(
    "/{customer_id}",
    response_model=CustomerRead
)
def retrieve_customer(
    customer_id: UUID,
    db: Session = Depends(get_db)
):

    customer = get_customer(db, customer_id)

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer
