from schemas.models import SchemaModel

sample_schema = {
    "tables": [
        {
            "name": "users",
            "columns": [
                {
                    "name": "id",
                    "type": "INTEGER"
                }
            ]
        }
    ]
}

validated = SchemaModel(**sample_schema)

print(validated)