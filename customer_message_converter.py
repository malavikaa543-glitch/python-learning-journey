import re
import json

print("AI CUSTOMER MESSAGE CONVERTER")

message = input("Enter customer message: ")

name_match = re.search(
    r"(?:i am|i'm|im)\s+([a-z]+)",
    message,
    re.IGNORECASE
)

product_match = re.search(
    r"need\s+(\d+)\s+([a-z]+)",
    message,
    re.IGNORECASE
)

location_match = re.search(
    r"delivered to\s+([a-z]+)",
    message,
    re.IGNORECASE
)

delivery_match = re.search(
    r"by\s+([a-z]+)",
    message,
    re.IGNORECASE
)

email_match = re.search(
    r"[\w.-]+@[\w.-]+\.\w+",
    message
)

customer = {
    "name": name_match.group(1) if name_match else None,
    "product": product_match.group(2) if product_match else None,
    "quantity": int(product_match.group(1)) if product_match else None,
    "location": location_match.group(1) if location_match else None,
    "delivery": delivery_match.group(1) if delivery_match else None,
    "email": email_match.group(0) if email_match else None
}

print("\nCONVERTED CUSTOMER DATA")
print(json.dumps(customer, indent=4))