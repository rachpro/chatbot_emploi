# Automatisation de la Collecte des Offres d'Emploi

Pour que votre chatbot dispose toujours des dernières offres d'emploi, il est essentiel d'automatiser l'exécution du scraper.

## Utilisation de Cron (Linux / macOS)

Cron est un planificateur de tâches intégré aux systèmes Unix.

### 1. Ouvrir l'éditeur de crontab
```bash
crontab -e
```

### 2. Ajouter une tâche planifiée
Pour exécuter le scraper tous les jours à minuit, ajoutez la ligne suivante à la fin du fichier :

```cron
0 0 * * * /usr/bin/python3 /chemin/vers/votre/projet/chatbot_emploi/scraping/scraper.py >> /chemin/vers/votre/projet/chatbot_emploi/scraping/scraper.log 2>&1
```

*Note : Remplacez `/chemin/vers/votre/projet/` par le chemin absolu vers votre dossier de projet.*

### 3. Explications de la syntaxe
- `0 0 * * *` : S'exécute à la minute 0 de l'heure 0 de chaque jour du mois, chaque mois et chaque jour de la semaine.
- `/usr/bin/python3` : Le chemin vers l'interpréteur Python.
- `>> ... 2>&1` : Redirige la sortie (standard et erreur) vers un fichier de log pour pouvoir vérifier le bon fonctionnement.

## Utilisation du Planificateur de tâches (Windows)

1. Ouvrez le **Planificateur de tâches**.
2. Cliquez sur **Créer une tâche de base**.
3. Donnez un nom (ex: "Scraper Chatbot Emploi").
4. Choisissez la fréquence (ex: "Tous les jours").
5. Pour l'action, choisissez **Démarrer un programme**.
6. Dans "Programme/script", mettez le chemin vers `python.exe`.
7. Dans "Ajouter des arguments", mettez le chemin vers votre script `scraper.py`.

## Recommandation pour la Production

Si vous hébergez votre application sur une plateforme comme **Heroku**, **Render** ou **Railway**, utilisez leurs outils intégrés de planification de tâches (Scheduler) qui sont souvent plus simples à configurer que Cron en ligne de commande.
