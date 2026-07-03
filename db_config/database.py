import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
import sys

# Forcer l'encodage UTF-8 pour la sortie standard sur Windows
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

load_dotenv()

def get_db_connection():
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "localhost"),
            database=os.getenv("DB_NAME", "chatbot_emploi_db"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD", "password"),
            port=os.getenv("DB_PORT", "5432"),
            cursor_factory=RealDictCursor,
            client_encoding='utf8' # Forcer l'encodage client en UTF-8
        )
        return conn
    except Exception as e:
        # Tenter de convertir l'erreur en chaîne de caractères de manière sécurisée
        try:
            error_msg = str(e)
        except UnicodeDecodeError:
            error_msg = repr(e) # Utiliser la représentation brute si le décodage échoue
        print(f"Erreur de connexion à la base de données : {error_msg}")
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
        print(f"Erreur lors de la sauvegarde de l'offre : {e}")
    finally:
        conn.close()

def search_jobs_by_skills(skills):
    conn = get_db_connection()
    if not conn: return []
    try:
        with conn.cursor() as cur:
            # Recherche d'offres contenant au moins une des compétences
            cur.execute(
                "SELECT * FROM jobs WHERE skills_required && %s ORDER BY created_at DESC LIMIT 5",
                (skills,)
            )
            return cur.fetchall()
    except Exception as e:
        print(f"Erreur lors de la recherche : {e}")
        return []
    finally:
        conn.close()

def log_interaction(user_id, message, detected_skills, bot_response):
    conn = get_db_connection()
    if not conn: return
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO user_interactions (user_id, message, detected_skills, bot_response)
                VALUES (%s, %s, %s, %s)
                """,
                (user_id, message, detected_skills, bot_response)
            )
        conn.commit()
    except Exception as e:
        print(f"Erreur lors du log de l'interaction : {e}")
    finally:
        conn.close()
