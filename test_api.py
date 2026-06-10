from pipeline.api_gen import generate_api

design = {
    "pages": [
        "login",
        "payments"
    ]
}

print(
    generate_api(design)
)