import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def generate_api(design):

    prompt = f"""
    You are an API architect.

    Based on this app design:

    {design}

    Generate backend API endpoints.

    Include:

    - path
    - method
    - request_fields

    Return JSON only.

    Example:

    {{
        "endpoints": [
            {{
                "path": "/login",
                "method": "POST",
                "request_fields": [
                    "email",
                    "password"
                ]
            }}
        ]
    }}
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        max_tokens=400,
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
        api = json.loads(output)

    except:
        api = {
            "endpoints": []
        }

    # Save generated artifact
    os.makedirs(
        "generated/api",
        exist_ok=True
    )

    with open(
        "generated/api/api_spec.json",
        "w"
    ) as f:
        json.dump(
            api,
            f,
            indent=4
        )

    return api