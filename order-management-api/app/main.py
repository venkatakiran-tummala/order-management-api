from fastapi import FastAPI

from app.routes.orders import router as orders_router

app = FastAPI(title="Order Management API", version="1.0.0")


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "order-management-api"}


app.include_router(orders_router)
