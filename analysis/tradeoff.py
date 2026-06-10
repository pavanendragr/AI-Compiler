def tradeoff_report(results):

    total = len(results)

    successes = sum(
        1 for r in results
        if r["success"]
    )

    success_rate = round(
        (successes / total) * 100,
        2
    )

    avg_latency = round(
        sum(
            r["latency"]
            for r in results
        ) / total,
        2
    )

    estimated_cost = round(
        total * 0.002,
        3
    )

    quality_score = round(
        success_rate / 10,
        2
    )

    return {
        "success_rate_percent": success_rate,
        "average_latency_sec": avg_latency,
        "estimated_cost_usd": estimated_cost,
        "quality_score_10": quality_score
    }