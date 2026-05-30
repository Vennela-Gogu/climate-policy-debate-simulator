import requests

OLLAMA_URL = "http://ollama:11434/api/generate"


def generate_argument(topic, stance, context_docs):

    context_text = ""

    for country_data in context_docs:

        country = country_data["country"]

        for policy in country_data["policies"]:

            context_text += (
                f"Country: {country}\n"
                f"Policy Title: {policy['title']}\n"
                f"Policy Content: {policy['content']}\n\n"
            )

    prompt = f"""
You are participating in an international climate policy debate.

Topic: {topic}

Your Position: {stance}

Relevant Policy Context:
{context_text}

Generate a concise debate statement (150-250 words).

If stance is SUPPORT:
- Defend the topic.

If stance is OPPOSE:
- Criticize the topic.

Use the policy context whenever relevant.
"""

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code == 200:
        return response.json()["response"]

    return f"Ollama error: {response.text}"