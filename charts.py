import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


def disease_pie_chart(disease_counts: dict):
    labels = list(disease_counts.keys())
    values = list(disease_counts.values())
    fig = px.pie(
        names=labels,
        values=values,
        title="Disease Distribution",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    return fig


def weekly_trend_chart(weekly_data: list):
    df = pd.DataFrame(weekly_data, columns=["Date", "Count"])
    fig = px.bar(
        df,
        x="Date",
        y="Count",
        title="Daily Predictions (Last 7 Days)",
        color="Count",
        color_continuous_scale="Blues"
    )
    return fig


def confidence_bar_chart(all_confidences: dict):
    fig = go.Figure(go.Bar(
        x=list(all_confidences.keys()),
        y=list(all_confidences.values()),
        marker_color=["green" if k == "Healthy" else "crimson"
                      for k in all_confidences.keys()]
    ))
    fig.update_layout(
        yaxis_title="Confidence (%)",
        xaxis_title="Disease Class",
        title="Model Confidence per Class"
    )
    return fig


def health_score_gauge(health_score: float):
    fig = go.Figure(go.Indicator(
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
    return fig


def humidity_scatter(df: pd.DataFrame):
    fig = px.scatter(
        df, x="humidity", y="confidence",
        color="disease",
        title="Humidity vs Confidence Score",
        labels={"humidity": "Humidity (%)", "confidence": "Confidence (%)"}
    )
    return fig


def temperature_scatter(df: pd.DataFrame):
    fig = px.scatter(
        df, x="temperature", y="confidence",
        color="disease",
        title="Temperature vs Confidence Score",
        labels={"temperature": "Temperature (°C)", "confidence": "Confidence (%)"}
    )
    return fig
