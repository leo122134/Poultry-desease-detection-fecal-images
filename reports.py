import streamlit as st
import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.units import inch
from datetime import datetime
import os
from database import get_all_predictions, get_stats, get_disease_counts


def generate_pdf_report():
    os.makedirs("database", exist_ok=True)
    report_path = "database/farm_report.pdf"
    doc = SimpleDocTemplate(report_path, pagesize=letter)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    title_style = ParagraphStyle(
        "Title",
        parent=styles["Title"],
        fontSize=20,
        textColor=colors.darkgreen,
        spaceAfter=12
    )
    elements.append(Paragraph("🐔 Poultry Disease Detection Report", title_style))
    elements.append(Paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles["Normal"]))
    elements.append(Spacer(1, 0.3 * inch))

    # Stats Summary
    stats = get_stats()
    elements.append(Paragraph("📊 Farm Summary", styles["Heading2"]))
    summary_data = [
        ["Metric", "Value"],
        ["Total Predictions", str(stats["total"])],
        ["Healthy Cases", str(stats["healthy"])],
        ["Infected Cases", str(stats["infected"])],
        ["Most Common Disease", stats["most_common"]],
        ["Health Score", f"{round((stats['healthy'] / stats['total']) * 100, 1)}%" if stats["total"] > 0 else "N/A"]
    ]
    summary_table = Table(summary_data, colWidths=[3 * inch, 3 * inch])
    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkgreen),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 12),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
        ("BACKGROUND", (0, 1), (-1, -1), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ]))
    elements.append(summary_table)
    elements.append(Spacer(1, 0.3 * inch))

    # Disease Counts
    elements.append(Paragraph("🦠 Disease Breakdown", styles["Heading2"]))
    disease_counts = get_disease_counts()
    disease_data = [["Disease", "Count"]]
    for disease, count in disease_counts.items():
        disease_data.append([disease.capitalize(), str(count)])
    disease_table = Table(disease_data, colWidths=[3 * inch, 3 * inch])
    disease_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.steelblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("BACKGROUND", (0, 1), (-1, -1), colors.lightblue),
    ]))
    elements.append(disease_table)
    elements.append(Spacer(1, 0.3 * inch))

    # Prediction History
    elements.append(Paragraph("📋 Prediction History", styles["Heading2"]))
    predictions = get_all_predictions()
    if predictions:
        history_data = [["ID", "Disease", "Confidence", "Severity", "Timestamp"]]
        for row in predictions[:20]:
            history_data.append([
                str(row[0]),
                str(row[2]).capitalize(),
                f"{row[3]:.2f}%",
                str(row[4]),
                str(row[7])
            ])
        history_table = Table(history_data, colWidths=[0.5*inch, 1.5*inch, 1.5*inch, 1.2*inch, 2*inch])
        history_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
        ]))
        elements.append(history_table)
    else:
        elements.append(Paragraph("No predictions recorded yet.", styles["Normal"]))

    doc.build(elements)
    return report_path


def show_reports():
    st.title("📄 Farm Reports")
    st.markdown("---")

    stats = get_stats()
    predictions = get_all_predictions()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Predictions", stats["total"])
    col2.metric("Healthy", stats["healthy"])
    col3.metric("Infected", stats["infected"])

    st.markdown("---")

    # Prediction History Table
    st.subheader("📋 Full Prediction History")
    if predictions:
        df = pd.DataFrame(predictions, columns=[
            "ID", "Image", "Disease", "Confidence",
            "Severity", "Humidity", "Temperature", "Timestamp"
        ])
        df = df.drop(columns=["Image"])
        df["Disease"] = df["Disease"].str.capitalize()
        df["Confidence"] = df["Confidence"].apply(lambda x: f"{x:.2f}%")
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No predictions recorded yet.")

    st.markdown("---")

    # PDF Export
    st.subheader("📥 Export PDF Report")
    if st.button("📄 Generate & Download PDF Report"):
        if stats["total"] == 0:
            st.warning("No data to export yet.")
        else:
            with st.spinner("Generating PDF report..."):
                report_path = generate_pdf_report()
            with open(report_path, "rb") as f:
                st.download_button(
                    label="⬇️ Download PDF Report",
                    data=f,
                    file_name="poultry_farm_report.pdf",
                    mime="application/pdf"
                )
            st.success("✅ PDF Report generated successfully!")
