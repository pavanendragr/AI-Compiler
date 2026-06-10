from openai import OpenAI
import os
import json
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def generate_design(intent_json):

    prompt = f"""
    You are a software architect.

    Based on this intent:

    {intent_json}

    Generate:

    1. Pages
    2. Backend modules
    3. Database entities
    4. User flows

    Return structured JSON only.

    Example:

    {{
        "pages": [
            "login",
            "dashboard"
        ],
        "backend_modules": [
            "auth",
            "payments"
        ],
        "database_entities": [
            "users",
            "payments"
        ],
        "user_flows": [
            "login",
            "checkout"
        ]
    }}
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        max_tokens=300,
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    output = response.choices[0].message.content

    # Remove markdown wrappers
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
            "pages": [],
            "backend_modules": [],
            "database_entities": [],
            "user_flows": []
        }