
import requests

# Ollama API address
url = "http://localhost:11434/api/generate"

print("================================")
print("       LOCAL AI CHATBOT")
print("================================")
print("Ask Qwen anything!")
print("Type 'exit' to close the chatbot.\n")

# Keep chatbot running
while True:

    # Get question from user
    prompt = input("You: ")

    # Exit condition
    if prompt.lower() == "exit":
        print("Chatbot closed. Goodbye!")
        break

    # Prepare data for Ollama
    data = {
        "model": "qwen3.5:2b",
        "prompt": prompt,
        "stream": False
    }

    try:
        # Send request to Ollama
        response = requests.post(
            url,
            json=data,
            timeout=120
        )

        # Check for errors
        response.raise_for_status()

        # Convert response to dictionary
        result = response.json()

        # Display AI answer
        print("\nQwen:", result["response"])
        print()

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)

