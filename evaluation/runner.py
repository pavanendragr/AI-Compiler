import json
import time

from pipeline.intent import extract_intent
from pipeline.design import generate_design
from pipeline.schema_gen import generate_schema
from validator.checker import validate_schema
from repair.fixer import repair_schema


def evaluate_prompt(prompt):

    start = time.time()

    try:

        intent = extract_intent(prompt)

        if "error" in intent:
            return {
                "prompt": prompt,
                "success": False,
                "failure_type": intent["error"],
                "latency": round(
                    time.time() - start,
                    2
                )
            }

        design = generate_design(intent)

        schema = generate_schema(design)

        validation = validate_schema(
            schema,
            design
        )

        repairs = 0

        if not validation["valid"]:

            repaired = repair_schema(
                schema,
                design
            )

            if isinstance(repaired, dict) and "schema" in repaired:
                schema = repaired["schema"]
            else:
                schema = repaired

            repairs += 1

            validation = validate_schema(
                schema,
                design
            )

        success = validation["valid"]

        return {
            "prompt": prompt,
            "success": success,
            "repairs": repairs,
            "failure_type": (
                None
                if success
                else str(validation["errors"])
            ),
            "latency": round(
                time.time() - start,
                2
            )
        }

    except Exception as e:

        return {
            "prompt": prompt,
            "success": False,
            "repairs": 0,
            "failure_type": str(e),
            "latency": round(
                time.time() - start,
                2
            )
        }


def run_evaluation():

    with open(
        "evaluation/prompts.json",
        "r"
    ) as f:
        data = json.load(f)

    prompts = (
        data["real_prompts"]
        +
        data["edge_cases"]
    )

    results = []

    for prompt in prompts:

        result = evaluate_prompt(
            prompt
        )

        results.append(result)

    success_count = sum(
        1
        for r in results
        if r["success"]
    )

    avg_latency = round(
        sum(
            r["latency"]
            for r in results
        ) / len(results),
        2
    )

    avg_repairs = round(
    sum(
        r.get("repairs", 0)
        for r in results
    ) / len(results),
    2
)

    summary = {
        "total_prompts": len(prompts),
        "success_rate": round(
            success_count
            / len(prompts)
            * 100,
            2
        ),
        "avg_latency": avg_latency,
        "avg_repairs": avg_repairs,
        "results": results
    }

    with open(
    "metrics/results.json",
    "w"
    ) as f:
        json.dump(
        summary,
        f,
        indent=4
    )

    print(
        "Evaluation completed"
    )

    print(
        f"Success Rate: {summary['success_rate']}%"
    )

    print(
        f"Average Latency: {summary['avg_latency']} sec"
    )

    print(
        f"Average Repairs: {summary['avg_repairs']}"
    )

    failure_types = {}

    for r in results:

        if not r["success"]:

            ft = r.get(
                "failure_type",
                "Unknown"
            )

            failure_types[ft] = (
                failure_types.get(
                    ft,
                    0
                )
                + 1
            )

    print(
        "Failure Types:"
    )

    print(
        failure_types
    )

if __name__ == "__main__":
    run_evaluation()