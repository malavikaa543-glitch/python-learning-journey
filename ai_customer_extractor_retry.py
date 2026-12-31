
import requests
import json

from pydantic import BaseModel, Field, ValidationError
from typing import Literal


# 1. Define customer data rules
class Customer(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=18)
    issue: str
    urgency: Literal["low", "medium", "high"]


# 2. Ollama configuration
url = "http://localhost:11434/api/generate"
MAX_RETRIES = 3

print("AI CUSTOMER EXTRACTOR WITH RETRIES")
print("----------------------------------")

message = input("Enter customer message: ")

# 3. Initial instructions
prompt = f"""
Extract customer information from this message:

{message}

Return ONLY JSON with these fields:
name, age, issue, urgency.

Urgency must be low, medium, or high.
If information is missing, use an empty string
for text or 0 for age. Do not invent details.
"""


# 4. Try extraction and validation
for attempt in range(MAX_RETRIES):

    print(f"\nAttempt {attempt + 1} of {MAX_RETRIES}")

    try:
        response = requests.post(
            url,
            json={
                "model": "qwen3.5:2b",
                "prompt": prompt,
                "format": "json",
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        ai_data = json.loads(result["response"])

        # 5. Validate AI output
        customer = Customer.model_validate(ai_data)

        print("\nCustomer information validated!")
        print(customer.model_dump())
        break

    except ValidationError as error:

        print("\nValidation failed:")
        print(error)

        if attempt == MAX_RETRIES - 1:
            print("\nMaximum retries reached.")
            print("Could not validate customer information.")
            break

        # 6. Give Qwen the error and request correction
        prompt = f"""
        Your previous JSON output failed validation.

        Original customer message:
        {message}

        Validation errors:
        {error}

        Correct the JSON and return ONLY valid JSON.

        Required fields:
        name, age, issue, urgency.

        Urgency must be low, medium, or high.
        Do not invent missing customer information.
        """

    except (requests.exceptions.RequestException,
            json.JSONDecodeError) as error:

        print("\nRequest or JSON error:", error)
        print("Stopping safely.")
        break
