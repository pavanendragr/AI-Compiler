from repair.fixer import repair_schema

broken_schema = {}

fixed_schema = repair_schema(broken_schema)

print(fixed_schema)