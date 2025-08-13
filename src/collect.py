# src/collect.py
import feedparser
from bs4 import BeautifulSoup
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

def parse_feed(url):
    """Récupère et nettoie un flux RSS"""
    feed = feedparser.parse(url)
    articles = []
    
    for entry in feed.entries:
        summary = BeautifulSoup(entry.get("summary", ""), "html.parser").get_text()
        title = entry.get("title", "")
        
        # Filtrage par mots-clés
        if contains_keyword(title + " " + summary, KEYWORDS):
            articles.append({
                "title": title,
                "link": entry.get("link"),
                "published": entry.get("published", ""),
                "summary": summary,
                "source": url
            })
    return articles

def collect_all_feeds():
    """Collecte et filtre tous les flux"""
    all_articles = []
    for url in RSS_FEEDS:
        try:
            articles = parse_feed(url)
            all_articles.extend(articles)
        except Exception as e:
            print(f"Erreur lors du traitement de {url}: {e}")
    return all_articles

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


