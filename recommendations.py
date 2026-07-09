import streamlit as st
from gemini_ai import get_recommendations, get_weather_disease_advice


def show_recommendations():
    st.title("💊 AI Treatment Recommendations")
    st.markdown("---")

    if "last_result" not in st.session_state:
        st.warning("⚠️ No prediction found. Please run Disease Detection first.")
        return

    result = st.session_state["last_result"]
    disease_name = result["disease_name"]
    confidence = result["confidence"]
    severity = result["severity"]
    weather = result.get("weather", {})

    col1, col2, col3 = st.columns(3)
    col1.metric("Detected Disease", disease_name)
    col2.metric("Confidence", f"{confidence:.2f}%")
    col3.metric("Severity", severity)

    st.markdown("---")

    st.subheader("💊 Treatment & Prevention Recommendations")
    with st.spinner("🤖 Generating AI recommendations via Gemini..."):
        recommendations = get_recommendations(disease_name, confidence, severity)

    st.markdown(recommendations)

    st.markdown("---")

    if weather and "temperature" in weather and "humidity" in weather:
        st.subheader("🌤️ Weather-Based Disease Advice")
        with st.spinner("🌍 Analyzing weather impact on disease..."):
            weather_advice = get_weather_disease_advice(
                disease_name,
                weather["temperature"],
                weather["humidity"]
            )
        st.markdown(weather_advice)

        col1, col2 = st.columns(2)
        col1.metric("Current Temperature", f"{weather['temperature']}°C")
        col2.metric("Current Humidity", f"{weather['humidity']}%")
    else:
        st.info("Weather data unavailable for correlation analysis.")
