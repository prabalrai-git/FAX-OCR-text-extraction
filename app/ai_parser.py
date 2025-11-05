import re
import json


def extract_order_data(ocr_text: str) -> dict:
    # Example: extract order number, date, and quantity from text
    data = {}
    order_no = re.search(r"Orders?\s*[:#-]?\s*(.+)", ocr_text, re.IGNORECASE)
    date = re.search(r"Date[:\- ]+(\d{4}-\d{2}-\d{2})", ocr_text)
    qty = re.search(r"Quantity[:\- ]+(\d+)", ocr_text)

    if order_no:
        data["order_number"] = order_no.group(1)
    if date:
        data["order_date"] = date.group(1)
    if qty:
        data["quantity"] = qty.group(1)

    return data if data else {"note": "No structured data found"}


def to_json(data: dict) -> str:
    return json.dumps(data)
