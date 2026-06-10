from repair.fixer import repair_schema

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

fixed = repair_schema(schema, design)

print(fixed)