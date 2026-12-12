
from fastapi import FastAPI

from app.api.v1.routes import (
    health,
    chat,
    customers
)


app = FastAPI(
    title="ShopAssist AI",
    description="AI-powered e-commerce customer support platform",
    version="1.0.0"
)


app.include_router(
    health.router,
    prefix="/api/v1"
)

app.include_router(
    chat.router,
    prefix="/api/v1"
)

app.include_router(
    customers.router,
    prefix="/api/v1"
)


@app.get("/")
def home():
    return {
        "application": "ShopAssist AI",
        "message": "Backend is running",
        "version": "1.0.0"
    }
