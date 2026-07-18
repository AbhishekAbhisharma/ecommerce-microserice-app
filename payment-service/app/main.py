from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String, Float
from .database import Base, engine, get_db

app = FastAPI(title="Payment Service")
Base.metadata.create_all(bind=engine)

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer)
    amount = Column(Float)
    status = Column(String(20))

@app.post("/payments/")
def process_payment(order_id: int, amount: float, db: Session = Depends(get_db)):
    pay = Payment(order_id=order_id, amount=amount, status="SUCCESS")
    db.add(pay)
    db.commit()
    db.refresh(pay)
    return {"status": "Payment Done", "payment_details": pay}

@app.get("/health")
def health(): return {"status": "Healthy"}
