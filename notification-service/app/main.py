from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String
from .database import Base, engine, get_db

app = FastAPI(title="Notification Service")
Base.metadata.create_all(bind=engine)

class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    message = Column(String(255))

@app.post("/notify/")
def send_notification(user_id: int, message: str, db: Session = Depends(get_db)):
    notification = Notification(user_id=user_id, message=message)
    db.add(notification)
    db.commit()
    db.refresh(notification)
    return {"status": "Sent", "data": notification}

@app.get("/health")
def health(): return {"status": "Healthy"}
