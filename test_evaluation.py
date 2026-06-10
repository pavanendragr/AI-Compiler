import json
from evaluation.runner import evaluate_prompt
from analysis.tradeoff import tradeoff_report

with open("tests/prompts.json", "r") as f:
    data = json.load(f)

all_prompts = (
    data["real_prompts"]
    + data["edge_cases"]
)

results = []

for p in all_prompts:

    result = evaluate_prompt(p)

    results.append(result)

    print(result)

successes = sum(
    1 for r in results
    if r["success"]
)

print("\nSuccess Rate:")

print(
    f"{successes}/{len(results)}"
)
print("\nTradeoff Report:")

print(
    tradeoff_report(results)
)