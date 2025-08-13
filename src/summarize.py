# src/summarize.py
from local_model import local_generate

def summarize_article(title, content):
    """Résumé court (1-2 phrases) avec modèle local"""
    prompt = f"""
    Résume en 1 à 2 phrases l'article suivant :
    Titre : {title}
    Contenu : {content}
    Résumé concis en français :
    """
    return local_generate(prompt, max_tokens=120)

def synthesize_day(articles):
    """Synthèse globale"""
    combined_text = "\n\n".join(
        f"- {a['title']}: {a['summary']}" for a in articles
    )
    prompt = f"""
    Voici une liste d'articles sur l'intelligence artificielle collectés aujourd'hui :
    {combined_text}

    Rédige une synthèse globale en français (5 à 10 points clés) qui résume les tendances majeures :
    """
    return local_generate(prompt, max_tokens=400)
