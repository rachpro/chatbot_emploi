# Chatbot d'Aide à l'Emploi (Burkina Faso)

Ce projet est un chatbot intelligent conçu pour aider les jeunes diplômés et demandeurs d'emploi à trouver des opportunités professionnelles correspondant à leurs compétences.

## Fonctionnalités
- **Analyse NLP** : Utilisation de SpaCy pour extraire les compétences techniques des messages utilisateurs.
- **Scraping** : Module de récupération d'offres d'emploi sur les portails locaux.
- **Base de données** : Stockage des offres et des interactions via PostgreSQL.
- **Interface Web** : Chatbot interactif moderne et réactif.

## Structure du Projet
- `backend/` : Serveur Flask gérant l'API du chatbot.
- `frontend/` : Interface utilisateur (HTML/CSS/JS).
- `nlp/` : Logique de traitement du langage naturel avec SpaCy.
- `scraping/` : Scripts pour collecter les offres d'emploi.
- `db_config/` : Configuration et scripts SQL pour PostgreSQL.

## Installation

1. **Cloner le projet** :
   ```bash
   git clone <url-du-repo>
   cd chatbot_emploi
   ```

2. **Créer un environnement virtuel et installer les dépendances** :
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python -m spacy download fr_core_news_sm
   ```

3. **Configurer la base de données** :
   - Copiez `.env.example` vers `.env` et remplissez vos informations de connexion PostgreSQL.
   - Exécutez le script SQL `db_config/init_db.sql` pour créer les tables.

4. **Lancer le serveur** :
   ```bash
   python backend/app.py
   ```
   L'application sera accessible sur `http://localhost:5000`.

## Auteurs
Projet tutoré - Équipe Chatbot Emploi
