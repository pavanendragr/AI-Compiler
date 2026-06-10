import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def generate_ui(design):

    prompt = f"""
    You are a UI architect.

    Based on this app design:

    {design}

    Generate UI configuration JSON.

    Include:

    - pages
    - components
    - forms
    - navigation

    Return JSON only.

    Example:

    {{
        "ui": {{
            "pages": [
                {{
                    "name": "login",
                    "components": [
                        "email_input",
                        "password_input",
                        "login_button"
                    ]
                }}
            ],
            "navigation": [
                "login",
                "dashboard"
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
        ui = json.loads(output)

    except:
        ui = {
            "ui": {
                "pages": [],
                "navigation": []
            }
        }

    # Save generated artifact
    os.makedirs(
        "generated/ui",
        exist_ok=True
    )

    with open(
        "generated/ui/ui_spec.json",
        "w"
    ) as f:
        json.dump(
            ui,
            f,
            indent=4
        )

    return ui