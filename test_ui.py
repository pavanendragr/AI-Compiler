from pipeline.ui_gen import generate_ui

design = {
    "pages": [
        "login",
        "dashboard"
    ]
}

print(
    generate_ui(design)
)