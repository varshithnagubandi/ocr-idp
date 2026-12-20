
import re
import json

# Text extracted from OEM document using OCR
ocr_text = """
HYUNDAI VEHICLE SPECIFICATIONS

Model Name: Creta
Engine: 1.5L Petrol
Fuel Type: Petrol
Max Power: 115 HP
Transmission: Automatic
"""

# Map different OEM field names to standard VES field names
field_mapping = {
    "vehicle_model": ["Model", "Model Name"],
    "engine": ["Engine"],
    "fuel_type": ["Fuel Type", "Fuel"],
    "horsepower": ["Max Power", "Horsepower"],
    "transmission": ["Transmission", "Gearbox"]
}

# Store extracted information
ves_data = {}

# Extract and map fields
for standard_field, labels in field_mapping.items():

    value = None

    for label in labels:
        pattern = rf"(?im)^{re.escape(label)}\s*:\s*(.+)$"
        match = re.search(pattern, ocr_text)

        if match:
            value = match.group(1).strip()
            break

    ves_data[standard_field] = value

# Validate required fields
print("VALIDATION RESULT:")

for field, value in ves_data.items():
    if value is None:
        print("Human review required:", field)
    else:
        print(field, ":", value)

# Convert to JSON
print("\nIDP OUTPUT (JSON):")

print(json.dumps(ves_data, indent=4))
