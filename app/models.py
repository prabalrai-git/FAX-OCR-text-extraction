from sqlalchemy import Column, Integer, String, Text
from .database import Base


class FaxOrder(Base):
    __tablename__ = "fax_orders"

    id = Column(Integer, primary_key=True, index=True)
    file_name = Column(String(255))
    ocr_text = Column(Text)
    extracted_data = Column(Text)  # JSON string
