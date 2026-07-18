from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String, Float
from .database import Base, engine, get_db

app = FastAPI(title="Product Service")
Base.metadata.create_all(bind=engine)

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    price = Column(Float)
    stock = Column(Integer)

@app.post("/products/")
def add_product(name: str, price: float, stock: int, db: Session = Depends(get_db)):
    prod = Product(name=name, price=price, stock=stock)
    db.add(prod)
    db.commit()
    db.refresh(prod)
    return prod

@app.get("/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    prod = db.query(Product).filter(Product.id == product_id).first()
    if not prod:
        raise HTTPException(status_code=404, detail="Product nahi mila")
    return prod

@app.get("/health")
def health(): return {"status": "Healthy"}
