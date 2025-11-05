import pytesseract
from PIL import Image
from pdf2image import convert_from_path
import os


def perform_ocr(file_path: str) -> str:
    text_output = ""

    try:
        ext = os.path.splitext(file_path)[1].lower()

        if ext == ".pdf":
            # Convert all PDF pages to images
            pages = convert_from_path(file_path)
            for i, page in enumerate(pages):
                temp_img = f"{file_path}_page_{i}.jpg"
                page.save(temp_img, "JPEG")
                text_output += pytesseract.image_to_string(Image.open(temp_img))
                os.remove(temp_img)
        else:
            # Normal image
            image = Image.open(file_path)
            text_output = pytesseract.image_to_string(image)

        return text_output.strip()

    except Exception as e:
        return f"OCR Error: {e}"
