Projet agent de veille technologique

1) Objectif :

    Collecter des informations récentes dans un domaine donné
    Analyser et filtrer le contenu pertinent
    Synthétiser les informations
    Automatiser la génération et l'envoi des rapports

2) Architecture

    API, Web scraping 
    --> Collecte et parsing
    --> LLM (Résumé & classif) 
    --> génération rapports 
    --> Distribution

3) Stack technique

    Collecte : newspaper3k, feedparser
    Parsing/Nettoyage : BeautifulSoup, re, pandas
    Résumé : Modèle opensource type Llama3 via HF
    Stockage : fichier JSON
    Rapport : markdown + pdfkit ou reportlab
    Automatisation : cron ou github actions


4) Fonctionnalités

    Collecte : récupérer les articles récents depuis 3-4 sources (RSS ou API).

    Filtrage : ne garder que ceux qui contiennent des mots-clés pertinents.

    Résumé automatique :

        Résumé court (2-3 phrases) pour chaque article.

        Synthèse globale (5-10 points clés).

    Rapport : générer un fichier .pdf.

    Distribution : envoyer par email à une adresse prédéfinie.