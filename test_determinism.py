from pipeline.intent import extract_intent

prompt = "Build a CRM with login and payments"

for i in range(3):

    result = extract_intent(prompt)

    print(result)