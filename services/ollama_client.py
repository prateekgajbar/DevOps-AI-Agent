import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_ollama(prompt, history=None):
    if history:
        conversation = ""

        for msg in history:
            if msg["role"] == "user":
                conversation += f"User: {msg['content']}\n"
            else:
                conversation += f"Assistant: {msg['content']}\n"

        prompt = conversation + f"\nUser: {prompt}\nAssistant:"

    data = {
        "model": "qwen3:4b",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=data)
    response.raise_for_status()

    result = response.json()

    return result.get("response", "")