import requests
import json

LM_STUDIO_URL = "http://127.0.0.1:1234/v1/chat/completions"
MODEL_NAME = "Qwen2.5-Coder-7B-Instruct-GGUF"


def generate_python_code(user_prompt):
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "system",
                "content": "Write short, correct Python code only."
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        "temperature": 0.0,
        "max_tokens": 256,
        "stream": True
    }

    response = requests.post(
        LM_STUDIO_URL,
        json=payload,
        stream=True,
        timeout=600
    )

    result = ""

    for line in response.iter_lines():
        if not line:
            continue

        line = line.decode("utf-8")

        if line.startswith("data: "):
            data = line.replace("data: ", "")

            if data == "[DONE]":
                break

            try:
                chunk = json.loads(data)
                delta = chunk["choices"][0]["delta"]
                if "content" in delta:
                    result += delta["content"]
            except json.JSONDecodeError:
                pass

    return result.strip()
