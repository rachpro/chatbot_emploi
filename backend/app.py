import sys
import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

# Ajouter le répertoire parent au chemin de recherche des modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Import des nouveaux modules corrigés
from nlp.nlp_model import extract_skills
from db_config.database import search_jobs_by_skills, log_interaction
from scraping.scraper import JobScraper

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app) # Autorise les requêtes depuis le frontend

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    user_id = data.get('user_id', 'anonymous')
    
    if not user_message:
        return jsonify({'response': "Veuillez envoyer un message."}), 400

    # 1. Analyse du message utilisateur avec SpaCy pour extraire les compétences
    detected_skills = extract_skills(user_message)
    
    if detected_skills:
        # 2. Recherche d'offres réelles dans la base PostgreSQL
        job_results = search_jobs_by_skills(detected_skills)
        
        if job_results:
            response_text = f"J'ai détecté les compétences suivantes : **{', '.join(detected_skills)}**. Voici les meilleures offres correspondantes au Burkina Faso :\n"
            for i, job in enumerate(job_results, 1):
                response_text += f"\n{i}. **{job['title']}** chez *{job['company']}* ({job['location']})\n   👉 [Voir l'offre]({job['url']})\n"
        else:
            response_text = f"J'ai bien noté vos compétences en **{', '.join(detected_skills)}**, mais je n'ai pas encore d'offres correspondantes dans ma base. Je continue mes recherches !"
    else:
        response_text = "Pourriez-vous me parler davantage de vos compétences techniques (ex: Comptabilité, Python, Gestion de projet, BTP) afin que je puisse vous proposer des offres adaptées ?"

    # 3. Enregistrement de l'interaction dans la base de données
    try:
        log_interaction(user_id, user_message, detected_skills, response_text)
    except:
        pass # Ignore si la base n'est pas encore configurée

    return jsonify({'response': response_text})

@app.route('/scrape', methods=['POST'])
def trigger_scrape():
    """Route pour lancer le scraping manuellement depuis l'interface si besoin"""
    try:
        scraper = JobScraper()
        jobs = scraper.run_all()
        return jsonify({"status": "success", "message": f"{len(jobs)} offres récupérées."})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    # On lance le serveur sur le port 5000
    app.run(debug=True, port=5000)
