from validator.checker import validate_schema

bad_schema = {
    "tables": [
        {
            "columns": []
        }
    ]
}

result = validate_schema(bad_schema)

print(result)