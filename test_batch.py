import json
from pipeline.intent import extract_intent

with open("tests/prompts.json", "r") as f:
    prompts = json.load(f)

for p in prompts:
    print("\nPROMPT:", p)
    result = extract_intent(p)
    print(result)