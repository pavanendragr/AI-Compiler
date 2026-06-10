from intent import extract_intent
from design import generate_design

prompt = "Build a CRM with login, contacts, dashboard, role-based access and premium payments"

intent = extract_intent(prompt)

design = generate_design(intent)

print(design)