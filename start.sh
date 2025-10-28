#!/bin/bash
set -e

echo "🚀 Démarrage de l'application..."

# Attendre que PostgreSQL soit prêt (simple et efficace)
echo "⏳ Attente de PostgreSQL..."
sleep 10

echo "✅ PostgreSQL devrait être prêt!"

# Créer les tables de la base de données
echo "📦 Création des tables..."
python -c "
from app.database import engine
from app.models import Base
from app.university_models import Base as UniversityBase

Base.metadata.create_all(bind=engine)
UniversityBase.metadata.create_all(bind=engine)
print('✅ Tables créées')
"

# Initialiser les FAQ automatiquement
echo "🎓 Initialisation automatique des FAQ..."
if [ -f "/app/init_faq_simple.py" ]; then
    python /app/init_faq_simple.py || echo "⚠️ Erreur lors de l'initialisation des FAQ"
else
    echo "❌ Fichier init_faq_simple.py non trouvé !"
fi

# Démarrer Ollama en arrière-plan
echo "🤖 Démarrage d'Ollama..."
ollama serve &

# Attendre qu'Ollama soit prêt
echo "⏳ Attente qu'Ollama soit prêt..."
sleep 10

# Télécharger le modèle Llama 3.2 si pas déjà présent
echo "📥 Vérification du modèle Llama 3.2..."
if ! ollama list | grep -q "llama3.2"; then
    echo "⬇️ Téléchargement de llama3.2..."
    ollama pull llama3.2
    echo "✅ Modèle téléchargé"
else
    echo "✅ Modèle déjà présent"
fi

# Démarrer FastAPI avec Uvicorn
echo "🌐 Démarrage de FastAPI sur le port 8023..."
uvicorn app.main:app --host 0.0.0.0 --port 8023 --reload

