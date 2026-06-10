from validator.consistency_checker import check_consistency

design = {
    "features": [
        "login",
        "payment"
    ]
}

ui = {
    "pages": [
        "login"
    ]
}

api = {
    "endpoints": [
        {
            "path": "/login"
        }
    ]
}

auth = {
    "auth": {
        "auth_type": "JWT"
    }
}

schema = {
    "tables": []
}

print(
    check_consistency(
        design,
        ui,
        api,
        auth,
        schema
    )
)