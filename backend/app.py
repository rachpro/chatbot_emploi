import sys
import os

# Ajouter le répertoire parent au chemin de recherche des modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask, request, jsonify, send_from_directory
from nlp.nlp_model import process_user_query
from scraping.scraper import scrape_jobs

app = Flask(__name__, static_folder='../frontend', static_url_path='')

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    
    if not user_message:
        return jsonify({'response': "Veuillez envoyer un message."}), 400

    # Analyse du message utilisateur avec SpaCy
    analysis_result = process_user_query(user_message)
    skills = analysis_result.get('skills', [])
    
    if skills:
        # Si des compétences sont détectées, on simule une recherche d'emploi
        # Dans un cas réel, on chercherait d'abord dans la base de données PostgreSQL
        # et on lancerait le scraping si nécessaire.
        jobs = []
        for skill in skills:
            jobs.extend(scrape_jobs(skill, "Ouagadougou"))
        
        # Limiter le nombre de résultats et formater la réponse
        unique_jobs = {job['title']: job for job in jobs}.values()
        job_list = list(unique_jobs)[:3]
        
        if job_list:
            response_text = f"Basé sur vos compétences en {', '.join(skills)}, voici quelques offres d'emploi à Ouagadougou :\n"
            for i, job in enumerate(job_list, 1):
                response_text += f"\n{i}. {job['title']} chez {job['company']} - {job['url']}"
            return jsonify({'response': response_text})
        else:
            return jsonify({'response': f"J'ai bien noté vos compétences en {', '.join(skills)}, mais je n'ai pas trouvé d'offres correspondantes pour le moment."})
    else:
        return jsonify({'response': "Pourriez-vous me parler davantage de vos compétences techniques (ex: Python, SQL, Analyse de données) afin que je puisse vous aider ?"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
