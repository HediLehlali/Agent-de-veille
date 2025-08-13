# src/main.py
from collect import collect_all_feeds
from history import init_db, save_articles
from summarize import summarize_article, synthesize_day
from generate_pdf import generate_pdf
from send_email import send_email_with_pdf
from datetime import datetime
import os

if __name__ == "__main__":
    init_db()

    # 1. Collecte
    articles = collect_all_feeds()

    # 2. Résumés
    for a in articles:
        a["short_summary"] = summarize_article(a["title"], a["summary"])

    # 3. Synthèse globale
    daily_synthesis = synthesize_day(articles)

    # 4. Historisation
    save_articles(articles)

    # 5. Génération PDF
    date_str = datetime.now().strftime("%Y-%m-%d")
    pdf_file = f"rapport_{date_str}.pdf"
    generate_pdf(pdf_file, daily_synthesis, articles)

    # 6. Envoi par email
    recipient = os.getenv("REPORT_RECIPIENT")  # à définir dans .env
    send_email_with_pdf(
        to_email=recipient,
        subject=f"Rapport de veille IA - {date_str}",
        body="Voici le rapport de veille IA du jour en pièce jointe.",
        pdf_path=pdf_file
    )
