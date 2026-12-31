
import requests

url = "http://localhost:11434/api/chat"

print("==============================")
print("     AI CHATBOT WITH MEMORY")
print("==============================")
print("Type 'exit' to close.\n")

# Store conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. Explain things in simple words."
    }
]

while True:
    prompt = input("You: ")

    if prompt.lower() == "exit":
        print("Chatbot closed. Goodbye!")
        break

    # Add user's message to history
    messages.append({
        "role": "user",
        "content": prompt
    })

    data = {
        "model": "qwen3.5:2b",
        "messages": messages,
        "stream": False
    }

    try:
        response = requests.post(
            url,
            json=data,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        ai_reply = result["message"]["content"]

        print("\nQwen:", ai_reply, "\n")

        # Add AI's reply to history
        messages.append({
            "role": "assistant",
            "content": ai_reply
        })

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)
        messages.pop()
