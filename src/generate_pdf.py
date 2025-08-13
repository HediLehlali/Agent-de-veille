# src/generate_pdf.py
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime

def generate_pdf(filename, synthesis, articles):
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    # Titre
    story.append(Paragraph(f"Rapport de veille IA – {datetime.now().strftime('%Y-%m-%d')}", styles["Title"]))
    story.append(Spacer(1, 12))

    # Synthèse globale
    story.append(Paragraph("Synthèse globale", styles["Heading2"]))
    for point in synthesis.split("\n"):
        story.append(Paragraph(point, styles["BodyText"]))
        story.append(Spacer(1, 6))

    # Articles
    story.append(Paragraph("Articles", styles["Heading2"]))
    for art in articles:
        story.append(Paragraph(f"<b>{art['title']}</b> ({art['link']})", styles["BodyText"]))
        story.append(Paragraph(f"Résumé : {art['short_summary']}", styles["BodyText"]))
        story.append(Spacer(1, 6))

    doc.build(story)
    print(f"✅ PDF généré : {filename}")
