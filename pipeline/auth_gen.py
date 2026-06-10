import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def generate_auth(design):

    prompt = f"""
    You are a security architect.

    Based on this app design:

    {design}

    Generate authentication and authorization configuration.

    Include:

    - auth_type
    - roles
    - permissions

    Return JSON only.

    Example:

    {{
        "auth": {{
            "auth_type": "JWT",
            "roles": [
                {{
                    "name": "admin",
                    "permissions": [
                        "manage_users",
                        "view_reports"
                    ]
                }},
                {{
                    "name": "user",
                    "permissions": [
                        "view_profile"
                    ]
                }}
            ]
        }}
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
        auth = json.loads(output)

    except:
        auth = {
            "auth": {
                "auth_type": "JWT",
                "roles": []
            }
        }

    # Save generated artifact
    os.makedirs(
        "generated/auth",
        exist_ok=True
    )

    with open(
        "generated/auth/auth_spec.json",
        "w"
    ) as f:
        json.dump(
            auth,
            f,
            indent=4
        )

    return auth