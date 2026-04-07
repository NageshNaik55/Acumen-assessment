from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal
from models.customer import Customer
from services.ingestion import ingest_data
from schemas import CustomerSchema

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/api/ingest")
def ingest(db: Session = Depends(get_db)):
    count = ingest_data(db)
    return {"status": "success", "records_processed": count}

@app.get("/api/customers", response_model=list[CustomerSchema])
def get_customers(page: int = 1, limit: int = 10, db: Session = Depends(get_db)):
    data = db.query(Customer).offset((page-1)*limit).limit(limit).all()
    return data

@app.get("/api/customers/{customer_id}", response_model=CustomerSchema)
def get_customer(customer_id: str, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter_by(customer_id=customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Not found")
    return customer
