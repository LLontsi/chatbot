from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
import logging

from . import crud, models, schemas
from .database import engine, get_db
from .llama_service import generate_response, check_ollama_health
from .university_service import search_university_knowledge

# Créer les tables dans la base de données
models.Base.metadata.create_all(bind=engine)

# Créer aussi les tables universitaires
try:
    from .university_models import Base as UniversityBase
    UniversityBase.metadata.create_all(bind=engine)
except:
    pass

app = FastAPI(
    title="Skuix IA - ChatBot API",
    description="Assistant intelligent utilisant Ollama + Llama 3.2 avec RAG optimisé",
    version="2.1.0"
)

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.get("/")
async def root():
    """Route racine pour vérifier que l'API fonctionne"""
    return {
        "message": "Bienvenue sur Skuix IA - Assistant Intelligent",
        "version": "2.1.0",
        "endpoints": {
            "POST /chat": "Discuter avec Skuix IA (recherche intelligente)",
            "POST /chat/rag": "Mode RAG optimisé (identique à /chat)",
            "GET /messages": "Récupérer l'historique des messages",
            "GET /health": "Vérifier la santé de l'API",
            "DELETE /messages": "Supprimer tous les messages"
        }
    }


@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """Vérifier la santé de l'API et des services"""
    ollama_status = check_ollama_health()
    
    return {
        "status": "healthy" if ollama_status else "degraded",
        "services": {
            "api": "running",
            "database": "connected",
            "ollama": "ready" if ollama_status else "unavailable"
        }
    }


@app.post("/chat/rag", response_model=schemas.MessageOut)
async def chat_rag(message: schemas.MessageCreate, db: Session = Depends(get_db)):
    """
    MODE RAG Intelligent - Skuix IA
    
    Identique à /chat - Recherche intelligente des FAQ pertinentes:
    1. Cherche les 10 FAQ les plus pertinentes
    2. Si FAQ trouvées, les utilise dans le contexte
    3. Sinon, utilise les connaissances générales de Llama
    
    Optimisé pour la rapidité et la pertinence.
    """
    try:
        logger.info(f"🔍 [RAG Mode - Skuix IA] Nouveau message: {message.content[:50]}...")
        
        # 1. Enregistrer le message utilisateur
        user_message = crud.create_message(
            db=db,
            content=message.content,
            sender="user"
        )
        logger.info(f"✅ Message utilisateur enregistré (ID: {user_message.id})")
        
        # 2. Recherche intelligente des FAQ pertinentes (TOP 10)
        logger.info("🔍 Recherche des FAQ pertinentes...")
        relevant_faqs = search_university_knowledge(db, message.content, limit=10)
        
        if relevant_faqs:
            logger.info(f"✅ {len(relevant_faqs)} FAQ pertinentes trouvées")
        else:
            logger.info("ℹ️ Aucune FAQ pertinente - utilisation des connaissances générales")
        
        # 3. Créer le prompt intelligent avec Skuix IA
        from .rag_service import generate_smart_rag_prompt
        smart_prompt = generate_smart_rag_prompt(message.content, relevant_faqs)
        
        # 4. Générer la réponse avec Llama
        logger.info("🤖 [Skuix IA] Génération de la réponse...")
        from .llama_service import generate_with_full_context
        bot_response_content = generate_with_full_context(smart_prompt)
        
        # 5. Ajouter le message d'introduction naturel
        intro = "Bonjour ! Je suis Skuix IA, ravi de vous aider.\n\n"
        
        # Vérifier si la réponse commence déjà par une salutation
        if not any(bot_response_content.lower().startswith(greeting) 
                   for greeting in ["bonjour", "salut", "hello", "bonsoir"]):
            bot_response_content = intro + bot_response_content
        
        # 6. Enregistrer la réponse
        bot_message = crud.create_message(
            db=db,
            content=bot_response_content,
            sender="bot"
        )
        logger.info(f"✅ Réponse enregistrée (ID: {bot_message.id})")
        
        return bot_message
    
    except Exception as e:
        logger.error(f"❌ Erreur RAG: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erreur serveur: {str(e)}")


@app.post("/chat", response_model=schemas.MessageOut)
async def chat(message: schemas.MessageCreate, db: Session = Depends(get_db)):
    """
    Endpoint principal - Skuix IA
    
    Recherche intelligente des FAQ pertinentes:
    1. Cherche les 10 FAQ les plus pertinentes
    2. Si FAQ trouvées, les utilise dans le contexte
    3. Sinon, utilise les connaissances générales de Llama
    
    Optimisé pour la rapidité et la pertinence.
    """
    try:
        logger.info(f"💬 [Skuix IA] Nouveau message: {message.content[:50]}...")
        
        # 1. Enregistrer le message utilisateur
        user_message = crud.create_message(
            db=db,
            content=message.content,
            sender="user"
        )
        logger.info(f"✅ Message utilisateur enregistré (ID: {user_message.id})")
        
        # 2. Recherche intelligente des FAQ pertinentes (TOP 10)
        logger.info("🔍 Recherche des FAQ pertinentes...")
        relevant_faqs = search_university_knowledge(db, message.content, limit=10)
        
        if relevant_faqs:
            logger.info(f"✅ {len(relevant_faqs)} FAQ pertinentes trouvées")
        else:
            logger.info("ℹ️ Aucune FAQ pertinente - utilisation des connaissances générales")
        
        # 3. Créer le prompt intelligent avec Skuix IA
        from .rag_service import generate_smart_rag_prompt
        smart_prompt = generate_smart_rag_prompt(message.content, relevant_faqs)
        
        # 4. Générer la réponse avec Llama
        logger.info("🤖 [Skuix IA] Génération de la réponse...")
        from .llama_service import generate_with_full_context
        bot_response_content = generate_with_full_context(smart_prompt)
        
        # 5. Ajouter le message d'introduction naturel
        intro = "Bonjour ! Je suis Skuix IA, ravi de vous aider.\n\n"
        
        # Vérifier si la réponse commence déjà par une salutation
        if not any(bot_response_content.lower().startswith(greeting) 
                   for greeting in ["bonjour", "salut", "hello", "bonsoir"]):
            bot_response_content = intro + bot_response_content
        
        # 6. Enregistrer la réponse du bot
        bot_message = crud.create_message(
            db=db,
            content=bot_response_content,
            sender="bot"
        )
        logger.info(f"✅ Réponse enregistrée (ID: {bot_message.id})")
        
        return bot_message
    
    except Exception as e:
        logger.error(f"❌ Erreur: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erreur serveur: {str(e)}")


@app.get("/messages", response_model=schemas.MessageList)
async def get_messages(
    skip: int = Query(0, ge=0, description="Nombre de messages à sauter"),
    limit: int = Query(100, ge=1, le=500, description="Nombre maximum de messages à retourner"),
    db: Session = Depends(get_db)
):
    """
    Récupérer l'historique des messages
    
    - skip: Pagination (messages à sauter)
    - limit: Nombre maximum de messages
    """
    messages = crud.get_messages(db, skip=skip, limit=limit)
    total = crud.count_messages(db)
    
    return schemas.MessageList(messages=messages, total=total)


@app.get("/messages/{message_id}", response_model=schemas.MessageOut)
async def get_message(message_id: int, db: Session = Depends(get_db)):
    """Récupérer un message spécifique par son ID"""
    message = crud.get_message_by_id(db, message_id=message_id)
    if message is None:
        raise HTTPException(status_code=404, detail="Message non trouvé")
    return message


@app.delete("/messages")
async def delete_messages(db: Session = Depends(get_db)):
    """Supprimer tous les messages (utile pour les tests)"""
    count = crud.delete_all_messages(db)
    return {"message": f"{count} messages supprimés"}


@app.on_event("startup")
async def startup_event():
    """Événement au démarrage de l'application"""
    logger.info("🚀 Démarrage de Skuix IA - Assistant Intelligent v2.1.0")
    logger.info("🔍 Vérification de la connexion à Ollama...")
    if check_ollama_health():
        logger.info("✅ Ollama est accessible")
        logger.info("🎯 Skuix IA est prêt à vous aider!")
    else:
        logger.warning("⚠️ Ollama n'est pas accessible - les réponses pourraient échouer")


@app.on_event("shutdown")
async def shutdown_event():
    """Événement à l'arrêt de l'application"""
    logger.info("Arrêt de l'API ChatBot...")


# Routes pour la gestion des FAQ universitaires

@app.get("/university/categories")
async def get_university_categories(db: Session = Depends(get_db)):
    """Récupérer toutes les catégories de FAQ disponibles"""
    from .university_service import get_all_categories
    categories = get_all_categories(db)
    return {"categories": categories}


@app.get("/university/faqs/{category}")
async def get_university_faqs_by_category(category: str, db: Session = Depends(get_db)):
    """Récupérer toutes les FAQ d'une catégorie spécifique"""
    from .university_service import get_faqs_by_category
    faqs = get_faqs_by_category(db, category)
    return {"category": category, "faqs": faqs, "total": len(faqs)}


@app.post("/university/faq")
async def add_university_faq(
    category: str,
    question: str,
    answer: str,
    keywords: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Ajouter une nouvelle FAQ à la base de connaissances"""
    from .university_service import add_university_faq
    faq = add_university_faq(db, category, question, answer, keywords)
    return {"message": "FAQ ajoutée avec succès", "id": faq.id}


@app.get("/university/search")
async def search_university_faqs(q: str, limit: int = 5, db: Session = Depends(get_db)):
    """Rechercher dans les FAQ universitaires"""
    results = search_university_knowledge(db, q, limit)
    return {"query": q, "results": results, "total": len(results)}
