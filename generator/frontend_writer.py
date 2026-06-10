import os


def write_frontend(ui):

    pages = ui.get(
        "ui",
        {}
    ).get(
        "pages",
        []
    )

    html = """
<!DOCTYPE html>
<html>
<head>
    <title>Generated App</title>

    <style>
        body{
            font-family:Arial;
            padding:40px;
            background:#f4f7fb;
        }

        .card{
            background:white;
            border-radius:16px;
            padding:25px;
            margin-bottom:20px;
            box-shadow:0 5px 18px rgba(0,0,0,.08);
        }

        h2{
            color:#2563eb;
        }

        ul{
            color:#475569;
        }
    </style>
</head>
<body>

<h1>Generated Frontend</h1>
"""

    for page in pages:

        page_name = page.get(
            "name",
            "Page"
        )

        components = page.get(
            "components",
            []
        )

        html += f"""
<div class="card">
    <h2>{page_name}</h2>
    <ul>
"""

        for component in components:

            html += f"<li>{component}</li>"

        html += """
    </ul>
</div>
"""

    html += """
</body>
</html>
"""

    # Create folder
    os.makedirs(
        "generated/frontend",
        exist_ok=True
    )

    # Write file
    with open(
        "generated/frontend/index.html",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(html)

    return {
        "success": True,
        "file": "generated/frontend/index.html"
    }