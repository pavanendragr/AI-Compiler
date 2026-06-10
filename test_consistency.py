from validator.checker import validate_schema

design = {
    "features": [
        "payments"
    ]
}

schema = {
    "tables": [
        {
            "name": "User",
            "columns": []
        }
    ]
}

result = validate_schema(schema, design)

print(result)