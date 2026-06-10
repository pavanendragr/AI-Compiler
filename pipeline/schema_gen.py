import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def generate_schema(design):

    prompt = f"""
    You are a database architect.

    Based on this app design:

    {design}

    Generate database schema JSON.

    Include:

    - tables
    - columns
    - data types

    Return JSON only.

    Example:

    {{
        "tables": [
            {{
                "name": "users",
                "columns": [
                    {{
                        "name": "id",
                        "type": "INTEGER PRIMARY KEY"
                    }},
                    {{
                        "name": "email",
                        "type": "VARCHAR"
                    }}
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
        schema = json.loads(output)

    except:
        schema = {
            "tables": []
        }

    # Save generated artifact
    os.makedirs(
        "generated/schema",
        exist_ok=True
    )

    with open(
        "generated/schema/schema.json",
        "w"
    ) as f:
        json.dump(
            schema,
            f,
            indent=4
        )

    return schema