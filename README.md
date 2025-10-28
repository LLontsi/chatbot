# 🎓 Chatbot Université de Yaoundé 1

## 🚀 Démarrage rapide

### Prérequis
- Docker et Docker Compose installés
- 8 GB RAM minimum
- Connexion Internet

### Installation

```bash
# 1. Extraire et naviguer
tar -xzf propentachat.tar.gz
cd propentachat

# 2. Lancer Docker
docker-compose up --build
```

⏱️ **Premier démarrage : 10-20 minutes** (téléchargement de Llama 3.2)

### Initialiser la base de connaissances (optionnel)

```bash
docker exec -it chatbot_api python init_university_data.py
```

### Tester

```bash
# Test rapide
curl http://localhost:8023/health

# Poser une question
curl -X POST http://localhost:8023/chat \
  -H "Content-Type: application/json" \
  -d '{"content": "Comment s'\''inscrire à l'\''université?"}'
```

## 🎯 Fonctionnalités

Le chatbot utilise **3 sources d'information** :

1. **🌐 Scraping en temps réel** sur uy1.cm et uy1.uninet.cm
2. **📚 Base FAQ locale** (20+ questions) dans PostgreSQL  
3. **🌍 Wikipedia** pour contexte général
4. **🤖 Llama 3.2** pour générer des réponses naturelles

## 📡 API Endpoints

| Endpoint | Méthode | Description |
|----------|---------|-------------|
| `/` | GET | Page d'accueil |
| `/health` | GET | Santé des services |
| `/chat` | POST | Poser une question |
| `/messages` | GET | Historique |
| `/docs` | GET | Documentation Swagger |

**URL de base** : `http://localhost:8023`

## 🧪 Tests

```bash
# Tester le scraping
docker exec -it chatbot_api python test_scraping.py

# Tester les FAQ
docker exec -it chatbot_api python test_university.py

# Tests complets
python test_api.py
```

## 🛠️ Commandes utiles

```bash
# Lancer en arrière-plan
docker-compose up -d

# Voir les logs
docker-compose logs -f api

# Arrêter
docker-compose down

# Redémarrer
docker-compose restart
```

## 📚 Documentation

- **SOLUTION_COMPLETE.md** - Vue d'ensemble complète
- **GUIDE_SCRAPING.md** - Détails sur le scraping web
- **GUIDE_UNIVERSITE.md** - Détails sur la base FAQ
- **QUICKSTART_UNIVERSITE.md** - Guide de démarrage

## 📊 Ports utilisés

- **8023** : API FastAPI
- **5433** : PostgreSQL
- **11434** : Ollama

## 🎓 Exemples de questions

- "Comment s'inscrire à l'Université de Yaoundé 1?"
- "Quelles filières sont disponibles?"
- "Combien coûtent les frais de scolarité?"
- "Où se trouve le campus?"
- "Y a-t-il des bourses d'études?"

## ✨ Architecture

```
┌─────────────┐
│  Utilisateur │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────┐
│    FastAPI (Port 8023)      │
└──────┬──────────────────────┘
       │
       ├─► 🌐 uy1.cm (scraping)
       ├─► 📚 PostgreSQL (FAQ)
       ├─► 🌍 Wikipedia
       └─► 🤖 Llama 3.2 (Ollama)
```

## 🔧 Dépannage

### Port déjà utilisé?
Modifiez le port dans `docker-compose.yml` et `.env`

### Ollama ne répond pas?
```bash
docker exec -it chatbot_api ollama serve
```

### Base de données vide?
```bash
docker exec -it chatbot_api python init_university_data.py
```

## 📞 Support

Consultez les logs en cas de problème :
```bash
docker-compose logs -f
```

---

**Développé pour l'Université de Yaoundé 1** 🎓
