import os


def write_schema(schema):

    tables = schema.get(
        "tables",
        []
    )

    sql = ""

    for table in tables:

        table_name = table["name"]

        sql += f"CREATE TABLE {table_name} (\n"

        columns = []

        for column in table["columns"]:

            columns.append(
                f'    {column["name"]} {column["type"]}'
            )

        sql += ",\n".join(columns)

        sql += "\n);\n\n"

    # Create folder
    os.makedirs(
        "generated/sql",
        exist_ok=True
    )

    # Write file
    with open(
        "generated/sql/schema.sql",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(sql)

    return {
        "success": True,
        "file": "generated/sql/schema.sql"
    }