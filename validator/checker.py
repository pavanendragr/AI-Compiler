def validate_schema(schema, design):

    errors = []

    tables = schema.get("tables", [])

    table_names = [
        table["name"].lower()
        for table in tables
    ]

    design_text = str(design).lower()

    # PAYMENT VALIDATION
    if "payment" in design_text:

        payment_exists = any(
            "payment" in name
            for name in table_names
        )

        if not payment_exists:
            errors.append(
                "Design requires payment but schema missing Payment table"
            )

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }