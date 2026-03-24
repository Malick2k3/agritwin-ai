from dataclasses import dataclass


@dataclass
class InferenceCandidate:
    label: str
    confidence: float


@dataclass
class InferenceResult:
    predicted_label: str
    confidence: float
    severity: str
    candidates: list[InferenceCandidate]


BASELINE_LABELS: dict[str, list[tuple[str, float, str]]] = {
    "tomato": [
        ("tomato_early_blight", 0.78, "high"),
        ("tomato_leaf_mold", 0.14, "medium"),
        ("healthy", 0.08, "low"),
    ],
    "potato": [
        ("potato_early_blight", 0.74, "high"),
        ("potato_late_blight", 0.18, "high"),
        ("healthy", 0.08, "low"),
    ],
    "maize": [
        ("maize_common_rust", 0.71, "medium"),
        ("maize_leaf_blight", 0.19, "high"),
        ("healthy", 0.10, "low"),
    ],
}


def run_baseline_inference(crop_name: str) -> InferenceResult:
    labels = BASELINE_LABELS.get(
        crop_name.strip().lower(),
        [
            ("healthy", 0.61, "low"),
            ("leaf_spot", 0.24, "medium"),
            ("unknown_stress", 0.15, "medium"),
        ],
    )
    top_label, top_confidence, severity = labels[0]
    candidates = [InferenceCandidate(label=label, confidence=score) for label, score, _ in labels]
    return InferenceResult(
        predicted_label=top_label,
        confidence=top_confidence,
        severity=severity,
        candidates=candidates,
    )
