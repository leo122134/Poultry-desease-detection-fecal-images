import streamlit as st
from gradcam import generate_gradcam


def show_explainability():
    st.title("🧠 Explainable AI — Grad-CAM Visualization")
    st.markdown("---")

    st.markdown("""
    **Grad-CAM** (Gradient-weighted Class Activation Mapping) highlights the regions 
    in the image that influenced the CNN model's prediction the most.
    """)

    if "last_result" not in st.session_state:
        st.warning("⚠️ No prediction found. Please run Disease Detection first.")
        return

    result = st.session_state["last_result"]
    image = result["image"]
    disease_name = result["disease_name"]
    confidence = result["confidence"]
    severity = result["severity"]

    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    col1.metric("Detected Disease", disease_name)
    col2.metric("Confidence", f"{confidence:.2f}%")
    col3.metric("Severity", severity)

    st.markdown("---")

    with st.spinner("🔥 Generating Grad-CAM heatmap..."):
        try:
            heatmap, superimposed = generate_gradcam(image)

            col1, col2, col3 = st.columns(3)

            with col1:
                st.subheader("📷 Original Image")
                st.image(image.resize((224, 224)), use_column_width=True)

            with col2:
                st.subheader("🌡️ Grad-CAM Heatmap")
                import matplotlib.pyplot as plt
                import numpy as np
                fig, ax = plt.subplots()
                ax.imshow(heatmap, cmap="jet")
                ax.axis("off")
                st.pyplot(fig)

            with col3:
                st.subheader("🔥 Superimposed")
                st.image(superimposed, use_column_width=True)

            st.markdown("---")
            st.subheader("📌 How to Read This")
            st.markdown("""
            | Color | Meaning |
            |-------|---------|
            | 🔴 Red / Yellow | High attention — CNN focused here most |
            | 🟢 Green | Moderate attention |
            | 🔵 Blue | Low attention — least influential region |

            The **superimposed image** shows exactly which part of the fecal sample 
            triggered the disease detection. Red areas are the most suspicious regions.
            """)

        except Exception as e:
            st.error(f"❌ Grad-CAM Error: {str(e)}")
            st.info("This may happen if the model architecture does not contain Conv2D layers accessible for Grad-CAM.")
