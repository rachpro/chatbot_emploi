import requests
from bs4 import BeautifulSoup
import sys
import os
import time
import random

# Ajouter le répertoire parent pour importer le modèle NLP et la base de données
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from nlp.nlp_model import extract_skills
from db_config.database import save_job

class JobScraper:
    def __init__(self):
        self.headers_list = [
            {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'},
            {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36'},
            {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.63 Safari/537.36'}
        ]

    def get_headers(self):
        return random.choice(self.headers_list)

    def scrape_bfemploi(self, max_pages=2):
        print("--- Scraping bfemploi.com ---")
        base_url = "https://www.bfemploi.com/emplois-annonces.html"
        jobs_found = []
        
        for i in range(1, max_pages + 1):
            url = base_url if i == 1 else f"{base_url}?page={i}"
            try:
                response = requests.get(url, headers=self.get_headers(), timeout=15)
                soup = BeautifulSoup(response.text, 'html.parser')
                links = soup.find_all("a", href=lambda x: x and "annonce-details" in x)
                
                processed_urls = set()
                for link in links:
                    job_url_suffix = link.get("href")
                    if job_url_suffix in processed_urls: continue
                    
                    title = link.get_text(strip=True)
                    if not title or title == "Plus d'infos": continue
                    
                    processed_urls.add(job_url_suffix)
                    job_url = "https://www.bfemploi.com/" + job_url_suffix
                    
                    company = "N/A"
                    location = "N/A"
                    parent_table = link.find_parent("table")
                    if parent_table:
                        info_table = parent_table.find_next_sibling("table")
                        if info_table:
                            info_text = info_table.get_text(" | ", strip=True)
                            parts = [p.strip() for p in info_text.split("|") if p.strip()]
                            if len(parts) >= 1: company = parts[0]
                            if len(parts) >= 2: location = parts[1]

                    job_data = self.format_job(title, company, location, job_url, "bfemploi.com")
                    save_job(job_data)
                    jobs_found.append(job_data)
                
                time.sleep(random.uniform(1, 3))
            except Exception as e:
                print(f"Erreur bfemploi page {i}: {e}")
        return jobs_found

    def scrape_emploiburkina(self, max_pages=2):
        print("--- Scraping emploiburkina.com ---")
        base_url = "https://www.emploiburkina.com/recherche-jobs-burkina-faso"
        jobs_found = []
        
        for i in range(0, max_pages):
            url = base_url if i == 0 else f"{base_url}?page={i}"
            try:
                response = requests.get(url, headers=self.get_headers(), timeout=15)
                if "security verification" in response.text.lower():
                    print("Bloqué par Cloudflare sur emploiburkina.")
                    break
                    
                soup = BeautifulSoup(response.text, 'html.parser')
                # Les titres sont dans des balises h3
                job_elements = soup.find_all("div", class_="job-description-wrapper") # À ajuster selon le HTML réel
                
                # Fallback: chercher les h3 qui contiennent des liens
                if not job_elements:
                    job_titles = soup.find_all("h3")
                    for h3 in job_titles:
                        link = h3.find("a")
                        if link:
                            title = link.get_text(strip=True)
                            job_url = "https://www.emploiburkina.com" + link.get("href")
                            
                            # Infos supplémentaires souvent dans le bloc suivant
                            parent = h3.find_parent("div")
                            company = "N/A"
                            location = "Burkina Faso"
                            
                            job_data = self.format_job(title, company, location, job_url, "emploiburkina.com")
                            save_job(job_data)
                            jobs_found.append(job_data)
                
                time.sleep(random.uniform(2, 4))
            except Exception as e:
                print(f"Erreur emploiburkina page {i}: {e}")
        return jobs_found

    def format_job(self, title, company, location, url, source):
        description = f"Offre d'emploi pour {title} chez {company} à {location}. Source: {source}"
        skills = extract_skills(title + " " + description)
        return {
            "title": title,
            "company": company,
            "location": location,
            "description": description,
            "skills_required": list(set(skills)),
            "url": url,
            "source": source
        }

    def scrape_wiijob(self, max_pages=2):
        print("--- Scraping wiijob.com ---")
        base_url = "https://wiijob.com/offres-emploi-localisation/burkina-faso/"
        jobs_found = []
        
        try:
            response = requests.get(base_url, headers=self.get_headers(), timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Wiijob utilise souvent des articles ou des div avec des classes spécifiques
            job_cards = soup.find_all("div", class_="elementor-post__card") or soup.find_all("article")
            
            for card in job_cards:
                title_tag = card.find("h3") or card.find("h2")
                if title_tag:
                    link = title_tag.find("a")
                    if link:
                        title = link.get_text(strip=True)
                        job_url = link.get("href")
                        
                        company = "N/A"
                        company_tag = card.find("div", class_="elementor-post__excerpt") # Exemple
                        if company_tag:
                            company = company_tag.get_text(strip=True)[:50]
                            
                        job_data = self.format_job(title, company, "Burkina Faso", job_url, "wiijob.com")
                        save_job(job_data)
                        jobs_found.append(job_data)
            
            time.sleep(random.uniform(2, 5))
        except Exception as e:
            print(f"Erreur wiijob: {e}")
        return jobs_found

    def run_all(self):
        all_results = []
        all_results.extend(self.scrape_bfemploi())
        all_results.extend(self.scrape_emploiburkina())
        all_results.extend(self.scrape_wiijob())
        print(f"\nTotal d'offres récupérées: {len(all_results)}")
        return all_results

if __name__ == '__main__':
    scraper = JobScraper()
    scraper.run_all()
