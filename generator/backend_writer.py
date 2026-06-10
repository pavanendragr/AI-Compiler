import os


def write_backend(api):

    endpoints = api.get(
        "endpoints",
        []
    )

    code = """
from fastapi import FastAPI

app = FastAPI()

"""

    for endpoint in endpoints:

        path = endpoint.get(
            "path",
            "/"
        )

        method = endpoint.get(
            "method",
            "GET"
        ).lower()

        func_name = path.replace(
            "/",
            "_"
        ).strip("_")

        if func_name == "":
            func_name = "root"

        code += f"""
@app.{method}("{path}")
def {func_name}():
    return {{
        "message": "{path} endpoint"
    }}

"""

    # Create folder
    os.makedirs(
        "generated/backend",
        exist_ok=True
    )

    # Write file
    with open(
        "generated/backend/main.py",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(code)

    return {
        "success": True,
        "file": "generated/backend/main.py"
    }