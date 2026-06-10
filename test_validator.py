from pipeline.intent import extract_intent
from pipeline.design import generate_design
from pipeline.schema_gen import generate_schema
from validator.checker import validate_schema

prompt = "Build a CRM with login, contacts, dashboard, role-based access and premium payments"

intent = extract_intent(prompt)

design = generate_design(intent)

schema = generate_schema(design)

validation = validate_schema(schema)

print(validation)