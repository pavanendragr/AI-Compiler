from openai import OpenAI
import json
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def extract_intent(user_prompt):

    # Basic guardrail
    if len(user_prompt.strip()) < 5:
        return {
            "error": "Prompt too vague or underspecified"
        }

    vague_words = [
        "hello",
        "hi",
        "app",
        "dashboard",
        "build something",
        "same app but different"
    ]

    if user_prompt.lower().strip() in vague_words:
        return {
            "error": "Prompt too vague or underspecified"
        }

    conflicting_patterns = [
        "without authentication",
        "free premium"
    ]

    for pattern in conflicting_patterns:
        if pattern in user_prompt.lower():
            return {
                "error": f"Conflicting requirement detected: {pattern}"
            }

    system_prompt = """
    You are an intent extraction engine.

    Convert app requests into structured JSON.

    Return JSON only.

    Example:

    {
        "project": {
            "type": "CRM",
            "features": [
                "login",
                "payments"
            ]
        }
    }
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        max_tokens=200,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    output = response.choices[0].message.content

    # Clean markdown JSON
    output = output.replace(
        "```json",
        ""
    ).replace(
        "```",
        ""
    ).strip()

    try:
        return json.loads(output)

    except:
        return {
            "error": "Invalid JSON returned"
        }