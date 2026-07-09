import os
import uuid
from datetime import datetime
from PIL import Image


def save_uploaded_image(uploaded_file) -> str:
    os.makedirs("uploads", exist_ok=True)
    ext = uploaded_file.name.split(".")[-1]
    filename = f"{uuid.uuid4().hex}.{ext}"
    path = os.path.join("uploads", filename)
    with open(path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return path


def get_timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def format_confidence(confidence: float) -> str:
    return f"{confidence:.2f}%"


def disease_color(disease_key: str) -> str:
    colors = {
        "healthy": "green",
        "cocci": "orange",
        "ncd": "red",
        "salmo": "red"
    }
    return colors.get(disease_key, "gray")


def severity_badge(severity: str) -> str:
    badges = {
        "Mild": "🟡 Mild",
        "Moderate": "🟠 Moderate",
        "Severe": "🔴 Severe",
        "N/A": "🟢 Healthy"
    }
    return badges.get(severity, severity)


def get_disease_emoji(disease_key: str) -> str:
    emojis = {
        "healthy": "✅",
        "cocci": "⚠️",
        "ncd": "🚨",
        "salmo": "🚨"
    }
    return emojis.get(disease_key, "❓")
