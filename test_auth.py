from pipeline.auth_gen import generate_auth

design = {
    "pages": [
        "login",
        "dashboard"
    ]
}

print(
    generate_auth(design)
)