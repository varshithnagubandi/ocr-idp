
import pytesseract
import requests
import json
from PIL import Image

# --------------------------------
# STEP 1: Connect Tesseract OCR
# --------------------------------

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# --------------------------------
# STEP 2: Read OEM document
# --------------------------------

image = Image.open("oem_specs.png")

ocr_text = pytesseract.image_to_string(image)

print("\nOCR EXTRACTED TEXT:")
print(ocr_text)


# --------------------------------
# STEP 3: Define standard VES fields
# --------------------------------

ves_schema = {
    "type": "object",
    "properties": {
        "vehicle_model": {"type": "string"},
        "engine": {"type": "string"},
        "fuel_type": {"type": "string"},
        "horsepower": {"type": "string"},
        "transmission": {"type": "string"}
    },
    "required": [
        "vehicle_model",
        "engine",
        "fuel_type",
        "horsepower",
        "transmission"
    ],
    "additionalProperties": False
}


# --------------------------------
# STEP 4: Send text to AI
# --------------------------------

prompt = f"""
You are an OEM vehicle document extraction assistant.

Understand the meaning of the fields in this document.

Map the extracted information to the standard VES fields.

Different OEMs may use different names for the same field.

For example:
Max Power, Maximum Output = horsepower
Gearbox Type = transmission
Vehicle = vehicle_model

Rules:
1. Extract only information present in the document.
2. Do not guess missing values.
3. If a value is missing, return an empty string.
4. Return all five standard VES fields.
5. Return valid JSON only.

OEM DOCUMENT TEXT:

{ocr_text}
"""

response = requests.post(
    "http://localhost:11434/api/chat",
    json={
        "model": "llama3.2:3b",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "format": ves_schema,
        "stream": False,
        "options": {
            "temperature": 0
        }
    },
    timeout=180
)

response.raise_for_status()

# --------------------------------
# STEP 5: Receive AI JSON output
# --------------------------------

ai_result = response.json()["message"]["content"]

ves_data = json.loads(ai_result)

# --------------------------------
# STEP 6: Validate required fields
# --------------------------------

print("\nVALIDATION RESULT:")

for field, value in ves_data.items():
    if not value:
        print("Human review required:", field)
    else:
        print(field, ":", value)

# --------------------------------
# STEP 7: Final VES JSON
# --------------------------------

print("\nFINAL IDP OUTPUT:")

print(json.dumps(ves_data, indent=4))

# Save output to a JSON file
with open("ves_output.json", "w") as file:
    json.dump(ves_data, file, indent=4)

print("\nJSON file generated successfully!")
