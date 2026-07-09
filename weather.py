import requests

WEATHER_API_KEY = "c67d280cba4cd5bb826afd062adcb43b"
DEFAULT_CITY = "Bahawalpur"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city: str = DEFAULT_CITY) -> dict:
    try:
        params = {
            "q": city,
            "appid": WEATHER_API_KEY,
            "units": "metric"
        }
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code != 200:
            return {"error": data.get("message", "Weather API error")}

        weather = {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "description": data["weather"][0]["description"].capitalize(),
            "icon": data["weather"][0]["icon"],
            "wind_speed": data["wind"]["speed"],
            "country": data["sys"]["country"]
        }
        return weather

    except Exception as e:
        return {"error": str(e)}


def analyze_disease_risk(temperature: float, humidity: float) -> dict:
    risks = []
    risk_level = "Low"

    if humidity > 80:
        risks.append("🔴 High humidity increases bacterial infection risk (Salmonella, Coccidiosis)")
        risk_level = "High"
    elif humidity > 60:
        risks.append("🟠 Moderate humidity — monitor flock regularly")
        if risk_level != "High":
            risk_level = "Moderate"

    if temperature > 35:
        risks.append("🔴 High temperature causes heat stress — weakens immunity")
        risk_level = "High"
    elif temperature < 10:
        risks.append("🟠 Cold temperature increases Newcastle Disease risk")
        if risk_level != "High":
            risk_level = "Moderate"
    else:
        risks.append("🟢 Temperature is within safe range")

    if humidity > 70 and temperature > 30:
        risks.append("🔴 Hot & humid conditions — very high Coccidiosis risk")
        risk_level = "High"

    if not risks:
        risks.append("🟢 Environmental conditions are favorable for poultry health")

    return {
        "risk_level": risk_level,
        "risks": risks
    }
