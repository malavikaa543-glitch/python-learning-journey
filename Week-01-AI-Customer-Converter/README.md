# AI Customer Message Converter

## Overview
An AI-powered Python application that converts unstructured customer messages into clean, structured customer information using a locally running LLM through Ollama.

## Features
- Extracts customer name, age, issue, and urgency.
- Uses Qwen 3.5 2B through Ollama.
- Validates extracted data using Pydantic.
- Handles missing customer information.
- Retries when AI output is empty or invalid.
- Handles connection and request errors.
- Displays structured JSON output.
- Supports continuous customer message input.

## Technologies Used
- Python
- Ollama
- Qwen 3.5 2B
- Requests
- Pydantic
- python-dotenv
- JSON

## Project Structure
```text
Week-01-AI-Customer-Converter/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env (local configuration; not committed)
```

## Setup Instructions

### 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project
```bash
cd Week-01-AI-Customer-Converter
```

### 3. Create a virtual environment
```bash
python -m venv .venv
```

### 4. Activate the environment (Windows PowerShell)
```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies
```bash
pip install -r requirements.txt
```

### 6. Install and start Ollama
Install Ollama and download the model:
```bash
ollama pull qwen3.5:2b
```

### 7. Run the application
```bash
python main.py
```

## Example Input
```text
Hi, I'm Rahul, I'm 22 years old.
My order is delayed.
```

## Example Output
```json
{
    "name": "Rahul",
    "age": 22,
    "issue": "Order delayed",
    "urgency": "medium"
}
```

## Validation and Error Handling
- Pydantic validates the extracted customer information.
- Invalid or empty AI responses trigger a retry (up to three attempts).
- Missing age is represented as null.
- Connection errors are handled safely without crashing the application.
- Customers below 18 are identified separately through an age-status check.

## Learning Outcomes
This project demonstrates Python fundamentals, API integration, local LLM usage, prompt engineering, structured data extraction, Pydantic validation, JSON handling, retry logic, and exception handling.