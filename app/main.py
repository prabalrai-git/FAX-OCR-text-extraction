from fastapi import FastAPI, UploadFile, File, Depends
from sqlalchemy.orm import Session
import os

from .database import Base, engine, SessionLocal
from .models import FaxOrder
from .ocr_service import perform_ocr
from .ai_parser import extract_order_data, to_json

# Create database
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Fax OCR Order System")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/upload")
def upload_fax(file: UploadFile = File(...), db: Session = Depends(get_db)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(file.file.read())

    ocr_text = perform_ocr(file_path)
    parsed_data = extract_order_data(ocr_text)

    new_order = FaxOrder(
        file_name=file.filename, ocr_text=ocr_text, extracted_data=to_json(parsed_data)
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return {
        "id": new_order.id,
        "file_name": new_order.file_name,
        "ocr_text_preview": ocr_text[:200],
        "parsed_data": parsed_data,
    }


@app.get("/orders")
def list_orders(db: Session = Depends(get_db)):
    return db.query(FaxOrder).all()
