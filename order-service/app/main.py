from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String, Float
import os, requests
from .database import Base, engine, get_db

app = FastAPI(title="Order Service")
Base.metadata.create_all(bind=engine)

PRODUCT_SERVICE_URL = os.getenv("PRODUCT_SERVICE_URL", "http://product-service:80")

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    product_id = Column(Integer)
    quantity = Column(Integer)
    total_amount = Column(Float)
    status = Column(String(20), default="Pending")

@app.post("/orders/")
def create_order(user_id: int, product_id: int, quantity: int, db: Session = Depends(get_db)):
    try:
        response = requests.get(f"{PRODUCT_SERVICE_URL}/products/{product_id}")
        if response.status_code == 404:
            raise HTTPException(status_code=400, detail="Galat Product ID")
        product = response.json()
    except:
        raise HTTPException(status_code=500, detail="Product Service down hai")

    if product["stock"] < quantity:
        raise HTTPException(status_code=400, detail="Stock kam hai!")

    total = product["price"] * quantity
    order = Order(user_id=user_id, product_id=product_id, quantity=quantity, total_amount=total)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

@app.get("/health")
def health(): return {"status": "Healthy"}
