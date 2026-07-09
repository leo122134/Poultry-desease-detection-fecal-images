import google.generativeai as genai

GEMINI_API_KEY = "AIzaSyCPTvIlktu78PvYR9yIjOaO2S1pUFyZ67k"

genai.configure(api_key=GEMINI_API_KEY)

def get_available_model():
    try:
        models = genai.list_models()
        for m in models:
            if "generateContent" in m.supported_generation_methods:
                if "flash" in m.name.lower():
                    return m.name.replace("models/", "")
        return "gemini-pro"
    except:
        return "gemini-pro"

def get_recommendations(disease_name: str, confidence: float, severity: str) -> str:
    try:
        model_name = get_available_model()
        model = genai.GenerativeModel(model_name)

        prompt = f"""
You are an expert poultry veterinarian. A CNN model has detected the following:

Disease: {disease_name}
Confidence: {confidence:.2f}%
Severity: {severity}

Please provide a detailed response with the following sections:
1. Disease Explanation (what it is, how it spreads)
2. Treatment Suggestions (medicines, dosage if applicable)
3. Prevention Methods (hygiene, biosecurity)
4. Isolation Recommendations (which birds, how long)
5. Feeding & Water Guidance (during recovery)
6. When to Call a Veterinarian

Keep the response practical and suitable for a poultry farmer.
"""
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"⚠️ Gemini AI Error: {str(e)}"


def get_weather_disease_advice(disease_name: str, temperature: float, humidity: float) -> str:
    try:
        model_name = get_available_model()
        model = genai.GenerativeModel(model_name)

        prompt = f"""
You are a poultry disease expert. Given the following environmental conditions:

Temperature: {temperature}°C
Humidity: {humidity}%
Recently Detected Disease: {disease_name}

Provide:
1. How these weather conditions affect the spread of {disease_name}
2. Specific precautions for these conditions
3. Risk level (Low / Medium / High) with explanation

Keep it concise and farmer-friendly.
"""
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"⚠️ Gemini AI Error: {str(e)}"