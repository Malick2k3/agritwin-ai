from app.services.inference import InferenceResult


def build_recommendation(result: InferenceResult) -> tuple[str, str, str]:
    if result.predicted_label == "healthy":
        return (
            "monitor",
            "The crop looks healthy right now.",
            "Keep monitoring the same field and upload a new image if symptoms become visible.",
        )

    if result.severity == "high":
        return (
            "act_now",
            "The model flagged a high-risk crop issue.",
            "Inspect the affected leaves closely, isolate the impacted area if possible, "
            "and seek agronomic guidance quickly.",
        )

    return (
        "monitor_closely",
        "The model detected a moderate crop issue.",
        "Monitor the field closely over the next few days and compare new images "
        "to confirm whether the symptoms are spreading.",
    )
