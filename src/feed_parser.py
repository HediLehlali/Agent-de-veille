# src/feed_parser.py
"""
Module de parsing de flux RSS/Atom avec gestion d'erreurs et retry logic
"""
import feedparser
from bs4 import BeautifulSoup
import time
from datetime import datetime
from typing import List, Dict, Optional
import logging

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FeedParser:
    """Parser de flux RSS/Atom avec gestion d'erreurs et retry"""
    
    def __init__(self, max_retries: int = 3, retry_delay: int = 2, timeout: int = 30):
        """
        Initialise le parser de flux
        
        Args:
            max_retries: Nombre maximum de tentatives en cas d'erreur
            retry_delay: Délai en secondes entre les tentatives
            timeout: Timeout en secondes pour les requêtes
        """
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.timeout = timeout
    
    def parse_feed(self, url: str) -> Optional[feedparser.FeedParserDict]:
        """
        Parse un flux RSS/Atom avec retry logic
        
        Args:
            url: URL du flux RSS/Atom
            
        Returns:
            Objet feedparser ou None en cas d'échec
        """
        for attempt in range(1, self.max_retries + 1):
            try:
                logger.info(f"Tentative {attempt}/{self.max_retries} pour {url}")
                feed = feedparser.parse(url)
                
                # Vérifier si le parsing a réussi
                if feed.bozo and feed.bozo_exception:
                    logger.warning(f"Erreur de parsing pour {url}: {feed.bozo_exception}")
                    if attempt < self.max_retries:
                        time.sleep(self.retry_delay)
                        continue
                    return None
                
                # Vérifier si le flux contient des entrées
                if not hasattr(feed, 'entries') or len(feed.entries) == 0:
                    logger.warning(f"Aucune entrée trouvée dans {url}")
                    return feed  # Retourner quand même le feed vide
                
                logger.info(f"✅ {len(feed.entries)} articles récupérés de {url}")
                return feed
                
            except Exception as e:
                logger.error(f"Erreur lors du parsing de {url} (tentative {attempt}/{self.max_retries}): {e}")
                if attempt < self.max_retries:
                    time.sleep(self.retry_delay * attempt)  # Backoff exponentiel
                else:
                    logger.error(f"Échec définitif pour {url} après {self.max_retries} tentatives")
                    return None
        
        return None
    
    def extract_articles(self, feed: feedparser.FeedParserDict, source_url: str) -> List[Dict]:
        """
        Extrait et nettoie les articles d'un flux parsé
        
        Args:
            feed: Objet feedparser parsé
            source_url: URL source du flux
            
        Returns:
            Liste d'articles nettoyés
        """
        articles = []
        
        if not feed or not hasattr(feed, 'entries'):
            return articles
        
        for entry in feed.entries:
            try:
                # Nettoyer le résumé HTML
                summary_html = entry.get("summary", "") or entry.get("description", "")
                summary = self._clean_html(summary_html)
                
                # Extraire les informations de l'article
                article = {
                    "title": entry.get("title", "").strip(),
                    "link": entry.get("link", "").strip(),
                    "published": self._parse_date(entry.get("published", "") or entry.get("updated", "")),
                    "summary": summary,
                    "source": source_url,
                    "author": entry.get("author", "").strip() if entry.get("author") else None,
                    "tags": [tag.get("term", "") for tag in entry.get("tags", [])] if entry.get("tags") else []
                }
                
                # Ne garder que les articles avec un titre et un lien
                if article["title"] and article["link"]:
                    articles.append(article)
                    
            except Exception as e:
                logger.warning(f"Erreur lors de l'extraction d'un article: {e}")
                continue
        
        return articles
    
    def _clean_html(self, html_content: str) -> str:
        """
        Nettoie le contenu HTML pour extraire le texte brut
        
        Args:
            html_content: Contenu HTML à nettoyer
            
        Returns:
            Texte nettoyé
        """
        if not html_content:
            return ""
        
        try:
            soup = BeautifulSoup(html_content, "html.parser")
            return soup.get_text(separator=" ", strip=True)
        except Exception as e:
            logger.warning(f"Erreur lors du nettoyage HTML: {e}")
            return html_content
    
    def _parse_date(self, date_string: str) -> str:
        """
        Parse et formate une date
        
        Args:
            date_string: Chaîne de date à parser
            
        Returns:
            Date formatée ou chaîne vide
        """
        if not date_string:
            return ""
        
        try:
            # feedparser peut parser automatiquement les dates
            # On retourne la chaîne originale si elle existe
            return date_string.strip()
        except Exception:
            return ""
    
    def parse_and_extract(self, url: str) -> List[Dict]:
        """
        Parse un flux et extrait les articles en une seule opération
        
        Args:
            url: URL du flux RSS/Atom
            
        Returns:
            Liste d'articles extraits
        """
        feed = self.parse_feed(url)
        if feed is None:
            return []
        
        return self.extract_articles(feed, url)


def parse_feed(url: str, max_retries: int = 3) -> List[Dict]:
    """
    Fonction utilitaire pour parser un flux rapidement
    
    Args:
        url: URL du flux RSS/Atom
        max_retries: Nombre maximum de tentatives
        
    Returns:
        Liste d'articles extraits
    """
    parser = FeedParser(max_retries=max_retries)
    return parser.parse_and_extract(url)


def parse_multiple_feeds(urls: List[str], max_retries: int = 3) -> List[Dict]:
    """
    Parse plusieurs flux RSS/Atom
    
    Args:
        urls: Liste d'URLs de flux
        max_retries: Nombre maximum de tentatives par flux
        
    Returns:
        Liste combinée de tous les articles
    """
    parser = FeedParser(max_retries=max_retries)
    all_articles = []
    
    for url in urls:
        try:
            articles = parser.parse_and_extract(url)
            all_articles.extend(articles)
        except Exception as e:
            logger.error(f"Erreur lors du traitement de {url}: {e}")
    
    return all_articles
