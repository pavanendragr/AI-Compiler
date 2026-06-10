def repair_schema(
    schema,
    design,
    api=None,
    auth=None,
    ui=None
):

    design_text = str(design).lower()

    if api is None:
        api = {}

    if auth is None:
        auth = {}

    if ui is None:
        ui = {}

    tables = schema.get(
        "tables",
        []
    )

    endpoints = api.get(
        "endpoints",
        []
    )

    # --------------------
    # PAYMENT REPAIR
    # --------------------

    if "payment" in design_text:

        payment_table_exists = any(
            "payment" in str(table).lower()
            for table in tables
        )

        if not payment_table_exists:

            tables.append({
                "name": "Payment",
                "columns": [
                    {
                        "name": "id",
                        "type": "INTEGER"
                    },
                    {
                        "name": "amount",
                        "type": "DECIMAL"
                    }
                ]
            })

        payment_api_exists = any(
            "payment" in str(endpoint).lower()
            for endpoint in endpoints
        )

        if not payment_api_exists:

            endpoints.append({
                "path": "/payment",
                "method": "POST",
                "request_fields": [
                    "amount"
                ]
            })

    # --------------------
    # LOGIN REPAIR
    # --------------------

    if "login" in design_text:

        login_api_exists = any(
            "login" in str(endpoint).lower()
            for endpoint in endpoints
        )

        if not login_api_exists:

            endpoints.append({
                "path": "/login",
                "method": "POST",
                "request_fields": [
                    "email",
                    "password"
                ]
            })

        if not auth.get(
            "auth"
        ):

            auth["auth"] = {
                "auth_type": "JWT",
                "roles": [
                    {
                        "name": "user",
                        "permissions": [
                            "basic_access"
                        ]
                    }
                ]
            }

    schema["tables"] = tables
    api["endpoints"] = endpoints

    return {
        "schema": schema,
        "api": api,
        "auth": auth,
        "ui": ui
    }