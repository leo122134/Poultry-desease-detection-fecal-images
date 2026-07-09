import streamlit as st
from PIL import Image
import os
from predict import predict_disease
from image_quality import analyze_image_quality
from severity import estimate_severity
from database import save_prediction
from weather import get_weather
from helpers import save_uploaded_image, severity_badge, get_disease_emoji
import plotly.graph_objects as go


def show_detection():
    st.title("🔬 Poultry Disease Detection")
    st.markdown("---")

    st.info("Upload a clear chicken fecal image for disease analysis.")

    uploaded_file = st.file_uploader(
        "📤 Upload Fecal Image",
        type=["jpg", "jpeg", "png"],
        help="Supported formats: JPG, JPEG, PNG"
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📷 Uploaded Image")
            st.image(image, use_column_width=True)

        # Image Quality Check
        with col2:
            st.subheader("🔍 Image Quality Analysis")
            with st.spinner("Analyzing image quality..."):
                quality = analyze_image_quality(image)

            if quality["passed"]:
                st.success("✅ Image quality is acceptable")
            else:
                st.error("❌ Image quality issues detected")
                for issue in quality["issues"]:
                    st.warning(issue)

            q1, q2 = st.columns(2)
            q1.metric("Blur Score", quality["blur_score"],
                      delta="✅ OK" if quality["blur_ok"] else "❌ Blurry")
            q2.metric("Brightness", quality["brightness"],
                      delta="✅ OK" if quality["brightness_ok"] else "❌ Issue")
            q1.metric("Resolution", f"{quality['resolution'][0]}x{quality['resolution'][1]}",
                      delta="✅ OK" if quality["resolution_ok"] else "❌ Low")
            q2.metric("Overexposed", f"{quality['overexposed_pct']}%",
                      delta="✅ OK" if quality["overexpose_ok"] else "❌ High")

        st.markdown("---")

        # Run Prediction
        if quality["passed"] or st.checkbox("⚡ Run prediction anyway (ignore quality issues)"):
            with st.spinner("🧠 Running CNN disease detection..."):
                result = predict_disease(image)

            disease_key = result["disease_key"]
            disease_name = result["disease_name"]
            confidence = result["confidence"]

            severity_result = estimate_severity(disease_key, confidence)
            severity = severity_result["severity"]

            # Fetch weather
            weather = get_weather()
            humidity = weather.get("humidity")
            temperature = weather.get("temperature")

            # Save to database
            image_path = save_uploaded_image(uploaded_file)
            save_prediction(image_path, disease_key, confidence, severity, humidity, temperature)

            # Store in session for other pages
            st.session_state["last_result"] = {
                "image": image,
                "disease_key": disease_key,
                "disease_name": disease_name,
                "confidence": confidence,
                "severity": severity,
                "weather": weather
            }

            st.markdown("---")
            st.subheader("📊 Detection Results")

            col1, col2, col3 = st.columns(3)
            emoji = get_disease_emoji(disease_key)

            with col1:
                if disease_key == "healthy":
                    st.success(f"{emoji} **{disease_name}**")
                else:
                    st.error(f"{emoji} **{disease_name}**")
                st.caption("Detected Disease")

            with col2:
                st.metric("Confidence Score", f"{confidence:.2f}%")

            with col3:
                st.metric("Severity Level", severity_badge(severity))

            st.info(f"💡 {severity_result['advice']}")

            st.markdown("---")
            st.subheader("📈 Confidence Distribution")

            fig = go.Figure(go.Bar(
                x=list(result["all_confidences"].keys()),
                y=list(result["all_confidences"].values()),
                marker_color=["green" if k == "Healthy" else "crimson"
                              for k in result["all_confidences"].keys()]
            ))
            fig.update_layout(
                yaxis_title="Confidence (%)",
                xaxis_title="Disease Class",
                title="Model Confidence per Class"
            )
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("---")
            st.success("✅ Result saved to database. Go to **AI Recommendations** or **Explainable AI** for more details.")
