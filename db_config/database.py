import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
import sys

load_dotenv()

def get_db_connection():
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "localhost"),
            database=os.getenv("DB_NAME", "chatbot_emploi_db"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD", "rachid226"), # J'ai mis votre mot de passe ici
            port=os.getenv("DB_PORT", "5432"),
            cursor_factory=RealDictCursor
        )
        return conn
    except Exception as e:
        # Cette partie est cruciale pour Windows
        print("--- ERREUR DE CONNEXION ---")
        try:
            # On essaie d'afficher l'erreur normalement
            print(f"Détail : {e}")
        except:
            # Si l'encodage échoue, on affiche la version brute (repr)
            print(f"Détail (brut) : {repr(e)}")
        return None

def save_job(job_data):
    conn = get_db_connection()
    if not conn: return
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO jobs (title, company, location, description, skills_required, url, source)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (url) DO NOTHING
                """,
                (job_data['title'], job_data['company'], job_data['location'], 
                 job_data['description'], job_data['skills_required'], 
                 job_data['url'], job_data['source'])
            )
        conn.commit()
    except Exception as e:
        print(f"Erreur sauvegarde : {repr(e)}")
    finally:
        conn.close()

def search_jobs_by_skills(skills):
    conn = get_db_connection()
    if not conn: return []
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM jobs WHERE skills_required && %s ORDER BY created_at DESC LIMIT 5",
                (skills,)
            )
            return cur.fetchall()
    except Exception as e:
        print(f"Erreur recherche : {repr(e)}")
        return []
    finally:
        conn.close()

def log_interaction(user_id, message, detected_skills, bot_response):
    conn = get_db_connection()
    if not conn: return
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO user_interactions (user_id, message, detected_skills, bot_response) VALUES (%s, %s, %s, %s)",
                (user_id, message, detected_skills, bot_response)
            )
        conn.commit()
    except Exception as e:
        print(f"Erreur log : {repr(e)}")
    finally:
        conn.close()
