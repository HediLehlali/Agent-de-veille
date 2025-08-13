# src/history.py
import sqlite3
from datetime import datetime
from collections import Counter

DB_FILE = "articles_history.db"

def init_db():
    """Crée la table si elle n'existe pas"""
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            link TEXT UNIQUE,
            published TEXT,
            summary TEXT,
            source TEXT,
            collected_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_articles(articles):
    """Enregistre de nouveaux articles (sans doublons)"""
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    inserted = 0
    for art in articles:
        try:
            cur.execute("""
                INSERT INTO articles (title, link, published, summary, source, collected_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                art["title"], art["link"], art["published"], art["summary"], art["source"],
                datetime.now().isoformat()
            ))
            inserted += 1
        except sqlite3.IntegrityError:
            # Doublon détecté via le lien
            pass
    conn.commit()
    conn.close()
    print(f"✅ {inserted} nouveaux articles enregistrés.")

def get_stats():
    """Retourne des statistiques simples"""
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    
    # Nombre total
    cur.execute("SELECT COUNT(*) FROM articles")
    total = cur.fetchone()[0]
    
    # Articles par source
    cur.execute("SELECT source, COUNT(*) FROM articles GROUP BY source")
    source_stats = cur.fetchall()
    
    conn.close()
    return {
        "total_articles": total,
        "articles_per_source": dict(source_stats)
    }
