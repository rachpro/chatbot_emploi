import spacy
from spacy.matcher import PhraseMatcher

# Liste de compétences prédéfinies pour le matching (basée sur la documentation)
SKILL_LIST = [
    "Python", "SQL", "Analyse de données", "Machine Learning", 
    "Développement Web", "JavaScript", "React", "Node.js", 
    "Gestion de projet", "Excel", "Statistiques", "R",
    "Java", "C++", "PHP", "HTML", "CSS"
]

try:
    nlp = spacy.load("fr_core_news_sm")
except OSError:
    import os
    os.system("python3 -m spacy download fr_core_news_sm")
    nlp = spacy.load("fr_core_news_sm")

def extract_skills(text):
    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
    patterns = [nlp.make_doc(skill) for skill in SKILL_LIST]
    matcher.add("SKILL_PATTERNS", patterns)
    
    doc = nlp(text)
    matches = matcher(doc)
    
    skills = []
    for match_id, start, end in matches:
        span = doc[start:end]
        skills.append(span.text)
    
    # Ajouter une détection simple par mots-clés pour les cas non capturés par le PhraseMatcher
    text_lower = text.lower()
    for skill in SKILL_LIST:
        if skill.lower() in text_lower and skill not in skills:
            skills.append(skill)
            
    return list(set(skills))

def process_user_query(query):
    skills = extract_skills(query)
    return {
        "skills": skills,
        "original_query": query
    }
