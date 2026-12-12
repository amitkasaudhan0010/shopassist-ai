from fastapi import FastAPI

app = FastAPI(
    title="Shopify API",
    description="This is a Shopify API built with FastAPI",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {"application": "ShopAssist AI",
        "message": "Welcome to ShopAssist AI",
        "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/api/v1/info")
async def info():
    return {
        "name": "ShopAssist AI",
        "version": "1.0.0",
        "description": "Intelligent customer support platform"
        }