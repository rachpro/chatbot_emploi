-- Création de la table des offres d'emploi
CREATE TABLE IF NOT EXISTS jobs (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    company VARCHAR(255) NOT NULL,
    location VARCHAR(255),
    description TEXT,
    skills_required TEXT[], -- Tableau de compétences extraites
    url TEXT UNIQUE,
    source VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Création de la table des interactions utilisateurs
CREATE TABLE IF NOT EXISTS user_interactions (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(100),
    message TEXT,
    detected_skills TEXT[],
    bot_response TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Index pour la recherche rapide par compétences
CREATE INDEX IF NOT EXISTS idx_jobs_skills ON jobs USING GIN (skills_required);
