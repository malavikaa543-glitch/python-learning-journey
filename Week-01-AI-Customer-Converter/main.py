
import requests
import json
import os

from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError
from typing import Literal


# 1. LOAD CONFIGURATION
load_dotenv()

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434/api/generate"
)

MODEL = os.getenv("OLLAMA_MODEL", "qwen3.5:2b")

MAX_RETRIES = 3


# 2. DEFINE CUSTOMER DATA STRUCTURE
class Customer(BaseModel):
    name: str = Field(min_length=2)
    age: int | None = None
    issue: str = Field(min_length=3)
    urgency: Literal["low", "medium", "high"]


# 3. DISPLAY APPLICATION HEADER
def display_header():

    print("\n======================================")
    print("     AI CUSTOMER MESSAGE CONVERTER")
    print("======================================")
    print("Convert messy customer messages")
    print("into clean, structured information.")
    print("\nType 'exit' to close the application.")


# 4. CREATE AI PROMPT
def create_prompt(message):

    prompt = f"""
You are a customer information extraction assistant.

Extract the following information:
1. name
2. age
3. issue
4. urgency

Rules:
- Return ONLY valid JSON.
- Do not include Markdown.
- Do not invent customer information.
- Name must be a string. If missing, use "Unknown".
- Age must be an integer or null if missing.
- Extract the actual age, even if below 18.
- Issue must be a meaningful string.
- If issue is missing, use "Not provided".
- Urgency must be low, medium, or high.
- Use high for urgent problems.
- Use medium for normal problems.
- Use low for non-urgent problems.

Customer message:
{message}

Expected JSON structure:
{{
    "name": "Rahul",
    "age": 22,
    "issue": "Order not delivered",
    "urgency": "high"
}}
"""

    return prompt


# 5. SEND REQUEST TO OLLAMA
def get_ai_response(prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "format": "json",
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    result = response.json()

    ai_response = result.get("response", "")

    if not isinstance(ai_response, str) or not ai_response.strip():
        raise ValueError("Ollama returned an empty AI response.")

    return ai_response


# 6. EXTRACT AND VALIDATE CUSTOMER DATA
def extract_customer(message):

    prompt = create_prompt(message)

    for attempt in range(1, MAX_RETRIES + 1):

        print(f"\nAI processing attempt {attempt}/{MAX_RETRIES}")

        try:

            # Get response from AI
            ai_response = get_ai_response(prompt)

            # Convert JSON text into Python dictionary
            ai_data = json.loads(ai_response)

            # Validate using Pydantic
            customer = Customer.model_validate(ai_data)

            print("\nCustomer information validated!")

            return customer

        except (ValidationError, json.JSONDecodeError, ValueError) as error:

            print("\nAI output validation failed:")
            print(error)

            if attempt == MAX_RETRIES:

                print("\nMaximum retries reached.")
                return None

            # Ask AI to correct its previous output
            prompt = f"""
Your previous output was empty, invalid JSON,
or failed customer data validation.

Original customer message:
{message}

Previous error:
{error}

Return corrected JSON with these fields:
name, age, issue, urgency.

Rules:
- Return ONLY valid JSON.
- Name must be a string.
- Age must be an integer or null if missing.
- Extract the actual age, even if below 18.
- Urgency must be low, medium, or high.
- Do not invent customer information.
"""

        except requests.exceptions.RequestException as error:

            print("\nOllama connection or request error:", error)
            print("Stopping safely.")
            return None

        except (KeyError, TypeError) as error:

            print("\nUnexpected AI response structure:", error)
            return None

    return None


# 7. DISPLAY CUSTOMER INFORMATION
def display_customer(customer):

    print("\n======================================")
    print("       EXTRACTED CUSTOMER DATA")
    print("======================================")

    print("Name    :", customer.name)
    print("Age     :", customer.age)
    print("Issue   :", customer.issue)
    print("Urgency :", customer.urgency)

    # Separate business eligibility rule
    if customer.age is None:
        print("Age Status: Not provided")
    elif customer.age < 18:
        print("Age Status: Below minimum age requirement")
    else:
        print("Age Status: Meets minimum age requirement")

    print("\nJSON OUTPUT:")
    print(customer.model_dump_json(indent=4))

    print("\n======================================")

# 8. MAIN PROGRAM
def main():

    display_header()

    while True:

        message = input("\nEnter customer message: ").strip()

        if message.lower() == "exit":

            print("\nAI Customer Converter closed. Goodbye!")
            break

        if not message:

            print("Please enter a customer message.")
            continue

        customer = extract_customer(message)

        if customer:

            display_customer(customer)

        else:

            print("\nCould not extract valid customer information.")


# 9. START APPLICATION
if __name__ == "__main__":

    main()
