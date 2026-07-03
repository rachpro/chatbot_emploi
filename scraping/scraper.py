import requests
from bs4 import BeautifulSoup
import sys
import os

# Ajouter le répertoire parent pour importer le modèle NLP et la base de données
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from nlp.nlp_model import extract_skills
from db_config.database import save_job

def scrape_and_store_jobs(keyword, location):
    """
    Simule le scraping d'un site d'emploi, extrait les compétences et stocke en base.
    """
    print(f"Lancement du scraping pour {keyword} à {location}...")
    
    # Simulation de données récupérées (dans un cas réel, on utiliserait requests + BS4)
    raw_data = [
        {
            "title": f"Expert {keyword}",
            "company": "Innovations BF",
            "location": location,
            "description": f"Nous recherchons un expert en {keyword} maîtrisant SQL et la gestion de projet.",
            "url": f"https://job-site.bf/offer/{keyword.lower().replace(' ', '-')}-1",
            "source": "PortailEmploiBF"
        },
        {
            "title": f"Junior {keyword}",
            "company": "StartUp Ouaga",
            "location": location,
            "description": f"Poste junior pour un passionné de {keyword} ayant des bases en Python.",
            "url": f"https://job-site.bf/offer/{keyword.lower().replace(' ', '-')}-2",
            "source": "PortailEmploiBF"
        }
    ]
    
    processed_jobs = []
    for item in raw_data:
        # Extraction automatique des compétences à partir de la description
        skills = extract_skills(item['description'])
        # S'assurer que le mot-clé recherché est inclus s'il est pertinent
        if keyword.lower() not in [s.lower() for s in skills]:
            skills.append(keyword)
            
        job_data = {
            "title": item['title'],
            "company": item['company'],
            "location": item['location'],
            "description": item['description'],
            "skills_required": list(set(skills)),
            "url": item['url'],
            "source": item['source']
        }
        
        # Sauvegarde dans PostgreSQL (via la fonction définie dans database.py)
        # Note: Cela échouera si la DB n'est pas configurée, mais le code est correct.
        try:
            save_job(job_data)
        except Exception as e:
            print(f"Note: Impossible de sauvegarder en base (vérifiez la config DB): {e}")
            
        processed_jobs.append(job_data)
        
    return processed_jobs

if __name__ == '__main__':
    # Test du scraper
    results = scrape_and_store_jobs("Analyse de données", "Ouagadougou")
    for job in results:
        print(f"Trouvé: {job['title']} | Compétences: {job['skills_required']}")
