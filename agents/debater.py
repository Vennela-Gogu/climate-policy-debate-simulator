import os
import requests


OLLAMA_URL = f"{os.getenv('OLLAMA_BASE_URL')}/api/generate"
MODEL_NAME = os.getenv("LLM_MODEL_NAME")


def generate_argument(topic, country, stance, context_docs):

    key_positions = "\n".join(
        f"- {item}" for item in context_docs.get("key_positions", [])
    )

    red_lines = "\n".join(
        f"- {item}" for item in context_docs.get("red_lines", [])
    )

    prompt = f"""
You are representing {country} in an international climate policy debate.

Debate Topic:
{topic}

Your stance:
{stance}


Your country's key policy positions:
{key_positions}

Your country's red lines:
{red_lines}

Instructions:
- Stay consistent with your country's policies.
- Follow your assigned stance ({stance}).
- Do not contradict your country's red lines.
- Respond as an official delegate.
- Keep the response professional and realistic.
- Limit the response to around 60-80 words.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        print("Sending request to Ollama...")

        response = requests.post(
            OLLAMA_URL,
            json=payload
        )

        print("STATUS:", response.status_code)
        print("TEXT:", response.text[:200])

        if response.status_code == 200:
            return response.json()["response"]
 
        return f"Ollama Error: {response.text}"

    except Exception as e:
        print("EXCEPTION:", str(e))
        return f"Error: {str(e)}"