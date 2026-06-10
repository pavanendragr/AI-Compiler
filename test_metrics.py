from metrics.tracker import save_metric

sample_result = {
    "success": True,
    "stage": "runtime"
}

save_metric(sample_result)

print("Metric saved")