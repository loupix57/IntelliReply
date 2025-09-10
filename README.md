# Répondeur intelligent – Architecture de base

Projet inspiré de `emxsys/callattendant` pour piloter un modem 56K (US Robotics 5637) et fournir un répondeur intelligent avec interface web, filtrage et enregistrement des messages.

Référence: [emxsys/callattendant](https://github.com/emxsys/callattendant/)

## Objectifs
- Démarrer un service Python qui écoute le modem (AT/pyserial).
- Gérer le flux d'appel (sonnerie, identification, accueil, décision, enregistrement).
- Exposer une interface web (Flask) de supervision.
- Persister les appels et messages (SQLite/SQLAlchemy).

## Arborescence

```
.
├─ app/
│  ├─ __init__.py
│  ├─ main.py              # Entrée Flask + wiring services
│  ├─ config.py            # Config (env, chemins, options)
│  ├─ templates/
│  ├─ static/
│  └─ resources/           # Fichiers audio prompts
├─ core/
│  ├─ __init__.py
│  ├─ modem/
│  │  ├─ __init__.py
│  │  ├─ driver.py         # Gestion du port série, commandes AT
│  │  ├─ at_commands.py    # Constantes/phrases AT pour USR5637
│  │  └─ detector.py       # Détection ring, caller ID
│  ├─ callflow/
│  │  ├─ __init__.py
│  │  ├─ engine.py         # State machine du flux d'appel
│  │  ├─ prompts.py        # Sélection des prompts/greetings
│  │  └─ actions.py        # Actions (répondre, raccrocher, enregistrer)
│  ├─ screening/
│  │  ├─ __init__.py
│  │  ├─ rules.py          # Listes blanche/noire, patterns
│  │  └─ services/
│  │     ├─ __init__.py
│  │     └─ nomorobo.py    # Exemple d'intégration service externe
│  └─ storage/
│     ├─ __init__.py
│     ├─ db.py             # Connexion SQLAlchemy
│     ├─ models.py         # Modèles (Call, Message, Contact)
│     └─ migrations/       # Migrations (placeholder)
├─ tests/
│  ├─ unit/
│  ├─ integration/
│  └─ e2e/
├─ scripts/
│  ├─ init_data.py         # Création de dossiers/DB de base
│  └─ run_dev.ps1          # Démarrage local Windows (conda)
├─ .env.example            # Variables d'environnement
└─ requirements.txt
```

## Démarrage rapide (dev)
1. Créer un environnement conda et l'activer (Windows PowerShell):
   - `conda activate intellireply`
2. Installer les dépendances: `pip install -r requirements.txt`
3. Lancer l'app web: `python -m app.main`

## Notes
- L'implémentation suit l'esprit de `callattendant` (Flask, pyserial) mais modularisée pour évoluer (filtrage, TTS/ASR futures).
- Le pilote modem cible d'abord USR5637 (Conexant), mais isole les commandes pour faciliter le support d'autres chipsets.

