from runtime.simulate import simulate_runtime

schema = {
    "tables": [
        {
            "name": "users",
            "columns": []
        }
    ]
}

result = simulate_runtime(schema)

print(result)