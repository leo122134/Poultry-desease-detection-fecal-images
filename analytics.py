import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from database import get_all_predictions, get_disease_counts, get_weekly_trends, get_stats


def show_analytics():
    st.title("📊 Farm Analytics Dashboard")
    st.markdown("---")

    stats = get_stats()
    predictions = get_all_predictions()

    # Quick Stats
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Uploads", stats["total"])
    col2.metric("Healthy Cases", stats["healthy"])
    col3.metric("Infected Cases", stats["infected"])
    col4.metric("Most Common", stats["most_common"])

    if stats["total"] == 0:
        st.warning("No predictions yet. Upload images in Disease Detection page.")
        return

    st.markdown("---")

    # Farm Health Score
    health_score = round((stats["healthy"] / stats["total"]) * 100, 1) if stats["total"] > 0 else 100
    st.subheader("🏥 Farm Health Score")
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=health_score,
        title={"text": "Farm Health Score (%)"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "green" if health_score > 70 else "orange" if health_score > 40 else "red"},
            "steps": [
                {"range": [0, 40], "color": "#ffcccc"},
                {"range": [40, 70], "color": "#fff3cc"},
                {"range": [70, 100], "color": "#ccffcc"}
            ]
        }
    ))
    st.plotly_chart(fig_gauge, use_container_width=True)

    st.markdown("---")

    col1, col2 = st.columns(2)

    # Disease Distribution Pie Chart
    with col1:
        st.subheader("🥧 Disease Distribution")
        disease_counts = get_disease_counts()
        if disease_counts:
            labels = list(disease_counts.keys())
            values = list(disease_counts.values())
            fig_pie = px.pie(
                names=labels,
                values=values,
                title="Disease Distribution",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            st.plotly_chart(fig_pie, use_container_width=True)

    # Weekly Trends Bar Chart
    with col2:
        st.subheader("📈 Weekly Detection Trends")
        weekly = get_weekly_trends()
        if weekly:
            df_weekly = pd.DataFrame(weekly, columns=["Date", "Count"])
            fig_bar = px.bar(
                df_weekly,
                x="Date",
                y="Count",
                title="Daily Predictions (Last 7 Days)",
                color="Count",
                color_continuous_scale="Blues"
            )
            st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("---")

    # Weather Correlation
    st.subheader("🌤️ Weather vs Disease Correlation")
    if predictions:
        df = pd.DataFrame(predictions, columns=[
            "id", "image_path", "disease", "confidence",
            "severity", "humidity", "temperature", "timestamp"
        ])
        df = df.dropna(subset=["humidity", "temperature"])

        if not df.empty:
            col1, col2 = st.columns(2)
            with col1:
                fig_hum = px.scatter(
                    df, x="humidity", y="confidence",
                    color="disease",
                    title="Humidity vs Confidence Score",
                    labels={"humidity": "Humidity (%)", "confidence": "Confidence (%)"}
                )
                st.plotly_chart(fig_hum, use_container_width=True)

            with col2:
                fig_temp = px.scatter(
                    df, x="temperature", y="confidence",
                    color="disease",
                    title="Temperature vs Confidence Score",
                    labels={"temperature": "Temperature (°C)", "confidence": "Confidence (%)"}
                )
                st.plotly_chart(fig_temp, use_container_width=True)
        else:
            st.info("No weather data available yet.")

    st.markdown("---")

    # Prediction History Table
    st.subheader("📋 Recent Prediction History")
    if predictions:
        df_display = pd.DataFrame(predictions, columns=[
            "ID", "Image", "Disease", "Confidence",
            "Severity", "Humidity", "Temperature", "Timestamp"
        ])
        df_display = df_display.drop(columns=["Image"])
        st.dataframe(df_display, use_container_width=True)
