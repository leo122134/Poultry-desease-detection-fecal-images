SEVERITY_COLORS = {
    "Mild": "🟡",
    "Moderate": "🟠",
    "Severe": "🔴",
    "N/A": "🟢"
}

SEVERITY_ADVICE = {
    "Mild": "Monitor the flock closely. Increase hygiene measures.",
    "Moderate": "Begin treatment immediately. Isolate affected birds.",
    "Severe": "Urgent veterinary intervention required. Full flock isolation.",
    "N/A": "No disease detected. Maintain regular farm hygiene."
}

def estimate_severity(disease_key: str, confidence: float) -> dict:
    if disease_key == "healthy":
        severity = "N/A"
    elif confidence < 60:
        severity = "Mild"
    elif confidence < 80:
        severity = "Moderate"
    else:
        severity = "Severe"

    return {
        "severity": severity,
        "icon": SEVERITY_COLORS[severity],
        "advice": SEVERITY_ADVICE[severity]
    }
