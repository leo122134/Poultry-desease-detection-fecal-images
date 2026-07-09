import streamlit as st
from weather import get_weather, analyze_disease_risk


def show_weather():
    st.title("🌤️ Weather Monitoring & Disease Risk")
    st.markdown("---")

    city = st.text_input("🏙️ Enter City Name", value="Bahawalpur")

    if st.button("🔍 Fetch Weather"):
        with st.spinner("Fetching weather data..."):
            weather = get_weather(city)

        if "error" in weather:
            st.error(f"❌ Weather Error: {weather['error']}")
            return

        st.markdown("---")
        st.subheader(f"📍 {weather['city']}, {weather['country']}")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("🌡️ Temperature", f"{weather['temperature']}°C",
                    delta=f"Feels like {weather['feels_like']}°C")
        col2.metric("💧 Humidity", f"{weather['humidity']}%")
        col3.metric("🌬️ Wind Speed", f"{weather['wind_speed']} m/s")
        col4.metric("🔵 Pressure", f"{weather['pressure']} hPa")

        st.info(f"☁️ Condition: **{weather['description']}**")

        st.markdown("---")
        st.subheader("⚠️ Disease Risk Analysis")

        risk = analyze_disease_risk(weather["temperature"], weather["humidity"])

        risk_color = {
            "Low": "success",
            "Moderate": "warning",
            "High": "error"
        }.get(risk["risk_level"], "info")

        getattr(st, risk_color)(f"**Overall Risk Level: {risk['risk_level']}**")

        for r in risk["risks"]:
            st.markdown(f"- {r}")

        st.markdown("---")
        st.subheader("📋 Poultry Health Advisory")
        st.markdown("""
        | Condition | Safe Range | Risk if Exceeded |
        |-----------|-----------|-----------------|
        | Temperature | 18°C – 32°C | Heat stress, weakened immunity |
        | Humidity | 40% – 60% | Bacterial & fungal growth |
        | Wind Speed | < 5 m/s | Respiratory disease risk |
        """)

        # Store weather in session
        st.session_state["current_weather"] = weather
