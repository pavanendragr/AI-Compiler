from intent import extract_intent

prompt = "Build a CRM with login, contacts, dashboard, role-based access and premium payments"

result = extract_intent(prompt)

print(result)