# src/collect.py
from feed_parser import parse_multiple_feeds
import json
from datetime import datetime

# --- Paramètres ---
RSS_FEEDS = [
    "https://techcrunch.com/tag/artificial-intelligence/feed/",
    "https://venturebeat.com/category/ai/feed/",
    "https://www.technologyreview.com/feed/"
]

KEYWORDS = [
    "artificial intelligence", "machine learning", "deep learning",
    "neural network", "generative ai", "llm", "nlp"
]

# --- Fonctions ---
def contains_keyword(text, keywords):
    """Vérifie si le texte contient au moins un mot-clé (insensible à la casse)"""
    text_lower = text.lower()
    return any(keyword.lower() in text_lower for keyword in keywords)

def filter_articles_by_keywords(articles, keywords):
    """Filtre les articles selon les mots-clés"""
    filtered = []
    for article in articles:
        title = article.get("title", "")
        summary = article.get("summary", "")
        if contains_keyword(title + " " + summary, keywords):
            filtered.append(article)
    return filtered

def collect_all_feeds():
    """Collecte et filtre tous les flux"""
    # Utiliser le nouveau feedparser pour récupérer tous les articles
    all_articles = parse_multiple_feeds(RSS_FEEDS, max_retries=3)
    
    # Filtrer par mots-clés
    filtered_articles = filter_articles_by_keywords(all_articles, KEYWORDS)
    
    return filtered_articles

def save_to_json(data, filename=None):
    """Sauvegarde les données collectées au format JSON"""
    if filename is None:
        filename = f"articles_{datetime.now().strftime('%Y-%m-%d')}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✅ Données sauvegardées dans {filename}")

# --- Lancement ---
# src/collect.py
from history import init_db, save_articles, get_stats
# ... reste du code précédent ...

if __name__ == "__main__":
    init_db()
    articles = collect_all_feeds()
    save_to_json(articles)   # Sauvegarde JSON journalier
    save_articles(articles)  # Historisation SQLite
    
    stats = get_stats()
    print("\n📊 Statistiques globales :")
    print(f"Nombre total d'articles : {stats['total_articles']}")
    for src, count in stats["articles_per_source"].items():
        print(f"  {src} : {count}")


