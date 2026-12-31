from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routes import products
from app.routes import orders

app = FastAPI(title="Inventory Management System")


# Create database tables
Base.metadata.create_all(bind=engine)
app.include_router(products.router)
app.include_router(orders.router)

@app.get("/")
def home():
    return {"message": "Inventory Management API is running"}