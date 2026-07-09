import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as st

st.set_page_config(
    page_title="Poultry Disease Detection System",
    page_icon="🐔",
    layout="wide",
    initial_sidebar_state="expanded"
)

os.makedirs("uploads", exist_ok=True)
os.makedirs("database", exist_ok=True)

from database import init_db
init_db()

st.sidebar.title("🐔 Poultry System")
st.sidebar.markdown("---")
st.sidebar.title("Navigation")

page = st.sidebar.radio("Go to", [
    "🏠 Home",
    "🔬 Disease Detection",
    "🧠 Explainable AI",
    "💊 AI Recommendations",
    "🌤️ Weather Monitoring",
    "📊 Farm Analytics",
    "📄 Reports"
])

st.sidebar.markdown("---")
st.sidebar.markdown("**Model Info**")
st.sidebar.info("Classes: Coccidiosis | Healthy | Newcastle | Salmonella")
st.sidebar.markdown("**Input Size:** 224x224")

if page == "🏠 Home":
    st.title("🐔 AI-Powered Smart Poultry Disease Detection System")
    st.markdown("---")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.success("✅ CNN Model Loaded")
    with col2:
        st.info("🌤️ Weather Monitoring Active")
    with col3:
        st.warning("🧠 Gemini AI Ready")

    st.markdown("---")
    st.subheader("📌 System Overview")
    st.markdown("""
    This system provides:
    - 🔬 **Real-time poultry disease detection** from fecal images
    - 📊 **Confidence scores** and **severity estimation**
    - 🧠 **Explainable AI** using Grad-CAM heatmaps
    - 💊 **AI-generated treatment recommendations** via Gemini
    - 🌤️ **Weather-based disease risk analysis**
    - 📈 **Farm analytics dashboard**
    - 📄 **PDF report generation**
    """)

    st.markdown("---")
    st.subheader("📊 Quick Statistics")

    from database import get_stats
    stats = get_stats()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Predictions", stats["total"])
    col2.metric("Healthy Cases", stats["healthy"])
    col3.metric("Infected Cases", stats["infected"])
    col4.metric("Most Common Disease", stats["most_common"])

elif page == "🔬 Disease Detection":
    from detection import show_detection
    show_detection()

elif page == "🧠 Explainable AI":
    from explainability import show_explainability
    show_explainability()

elif page == "💊 AI Recommendations":
    from recommendations import show_recommendations
    show_recommendations()

elif page == "🌤️ Weather Monitoring":
    from weather_monitor import show_weather
    show_weather()

elif page == "📊 Farm Analytics":
    from analytics import show_analytics
    show_analytics()

elif page == "📄 Reports":
    from reports import show_reports
    show_reports()
