import pytesseract
from PIL import Image
# Connect Python to Tesseract
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)
# Open OEM image
image = Image.open("oem_specs.png")
# Extract text
text = pytesseract.image_to_string(image)
print("OCR EXTRACTED TEXT:")
print(text)