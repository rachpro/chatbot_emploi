# Guide de Configuration PostgreSQL pour le Chatbot Emploi

Ce guide vous explique comment configurer une base de données PostgreSQL réelle pour stocker les offres d'emploi collectées par le scraper.

## Option 1 : PostgreSQL en local (Installation sur votre machine)

### 1. Installation
- **Windows** : Téléchargez l'installateur sur [postgresql.org](https://www.postgresql.org/download/windows/).
- **Linux (Ubuntu/Debian)** :
  ```bash
  sudo apt update
  sudo apt install postgresql postgresql-contrib
  ```
- **macOS** : Utilisez Homebrew : `brew install postgresql`.

### 2. Création de la base de données
Connectez-vous à PostgreSQL avec l'utilisateur par défaut :
```bash
sudo -u postgres psql
```
Ensuite, exécutez les commandes SQL suivantes :
```sql
CREATE DATABASE chatbot_emploi_db;
CREATE USER user_chatbot WITH PASSWORD 'votre_mot_de_passe_securise';
GRANT ALL PRIVILEGES ON DATABASE chatbot_emploi_db TO user_chatbot;
\q
```

### 3. Initialisation des tables
Utilisez le script SQL fourni dans le projet :
```bash
psql -h localhost -U user_chatbot -d chatbot_emploi_db -f db_config/init_db.sql
```

## Option 2 : PostgreSQL dans le Cloud (Solution recommandée pour la production)

Vous pouvez utiliser des services managés gratuits ou payants comme :
- **Neon.tech** (Gratuit, très simple à configurer)
- **Supabase** (Offre une base PostgreSQL avec des fonctionnalités supplémentaires)
- **ElephantSQL** (Propose des instances PostgreSQL partagées gratuites)

### Étapes pour Neon.tech :
1. Créez un compte sur [neon.tech](https://neon.tech/).
2. Créez un nouveau projet et une base de données nommée `chatbot_emploi_db`.
3. Récupérez la **Connection String** (URL de connexion).
4. Copiez les informations dans votre fichier `.env`.

## Mise à jour du fichier .env

Dans le répertoire racine de votre projet, créez ou modifiez le fichier `.env` :

```env
DB_HOST=votre_host (ex: localhost ou l'adresse fournie par le cloud)
DB_NAME=chatbot_emploi_db
DB_USER=votre_utilisateur
DB_PASSWORD=votre_mot_de_passe
DB_PORT=5432
```

## Vérification de la connexion

Pour tester si votre backend parvient à se connecter à la base de données, lancez le script de test suivant :
```bash
python3 db_config/database.py
```
Si aucune erreur n'apparaît, la connexion est établie !
