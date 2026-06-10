import json


def save_metric(result):

    with open("metrics/results.json", "r") as f:
        data = json.load(f)

    data.append(result)

    with open("metrics/results.json", "w") as f:
        json.dump(data, f, indent=4)