import os
import numpy as np
import tensorflow as tf
from PIL import Image
import streamlit as st

MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mobilenetv2_poultry_disease_model.keras")

CLASS_NAMES = {
    0: "cocci",
    1: "healthy",
    2: "ncd",
    3: "salmo"
}

DISEASE_FULL_NAMES = {
    "cocci": "Coccidiosis",
    "healthy": "Healthy",
    "ncd": "Newcastle Disease",
    "salmo": "Salmonella"
}

@st.cache_resource
def load_model():
    model = tf.keras.models.load_model(MODEL_PATH)
    return model

def preprocess_image(image: Image.Image):
    img = image.resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

def predict_disease(image: Image.Image):
    model = load_model()
    img_array = preprocess_image(image)
    predictions = model.predict(img_array)
    predicted_index = np.argmax(predictions[0])
    confidence = float(np.max(predictions[0])) * 100
    disease_key = CLASS_NAMES[predicted_index]
    disease_name = DISEASE_FULL_NAMES[disease_key]
    all_confidences = {
        DISEASE_FULL_NAMES[CLASS_NAMES[i]]: round(float(predictions[0][i]) * 100, 2)
        for i in range(len(CLASS_NAMES))
    }
    return {
        "disease_key": disease_key,
        "disease_name": disease_name,
        "confidence": round(confidence, 2),
        "all_confidences": all_confidences,
        "raw_predictions": predictions
    }
