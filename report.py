from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os

def create_report(crop, disease, weather, answer):

    os.makedirs("reports", exist_ok=True)

    filename = "reports/Farmer_Report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>Farmer Advisory Report</b>", styles["Title"]))

    story.append(Paragraph(f"<b>Crop:</b> {crop}", styles["BodyText"]))

    story.append(Paragraph(f"<b>Disease:</b> {disease}", styles["BodyText"]))

    if weather:

        story.append(
            Paragraph(
                f"<b>Temperature:</b> {weather['temperature']} °C",
                styles["BodyText"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Humidity:</b> {weather['humidity']} %",
                styles["BodyText"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Condition:</b> {weather['condition']}",
                styles["BodyText"]
            )
        )

    story.append(Paragraph("<b>AI Recommendation</b>", styles["Heading2"]))

    story.append(Paragraph(answer, styles["BodyText"]))

    doc.build(story)

    return filename