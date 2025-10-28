import requests
import logging
from typing import Optional
from .config import get_settings

settings = get_settings()
logger = logging.getLogger(__name__)


def generate_response(user_message: str, wiki_context: Optional[str] = None) -> str:
    """
    Générer une réponse avec Ollama et Llama 3.2
    
    Args:
        user_message: Message de l'utilisateur
        wiki_context: Contexte optionnel depuis Wikipedia
    
    Returns:
        Réponse générée par le modèle
    """
    try:
        # Construire le prompt avec contexte si disponible
        if wiki_context:
            prompt = f"""Contexte depuis Wikipedia:
{wiki_context}

Question de l'utilisateur: {user_message}

Réponds à la question en utilisant le contexte fourni si pertinent. Sois précis et concis."""
        else:
            prompt = user_message
        
        # URL de l'API Ollama
        ollama_url = f"http://{settings.OLLAMA_HOST}:{settings.OLLAMA_PORT}/api/generate"
        
        # Payload pour Ollama
        payload = {
            "model": settings.OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "num_predict": 500  # Nombre de tokens à générer (remplace max_tokens)
            }
        }
        
        logger.info(f"Envoi de la requête à Ollama: {ollama_url}")
        
        # Appeler l'API Ollama
        response = requests.post(
            ollama_url,
            json=payload,
            timeout=60  # Timeout de 60 secondes
        )
        
        response.raise_for_status()
        
        # Extraire la réponse
        result = response.json()
        bot_response = result.get("response", "")
        
        if not bot_response:
            logger.warning("Réponse vide reçue d'Ollama")
            return "Désolé, je n'ai pas pu générer une réponse."
        
        logger.info(f"Réponse générée avec succès: {len(bot_response)} caractères")
        return bot_response.strip()
    
    except requests.exceptions.Timeout:
        logger.error("Timeout lors de la génération de la réponse avec Ollama")
        return "Désolé, le temps de réponse a expiré. Veuillez réessayer."
    
    except requests.exceptions.ConnectionError:
        logger.error("Impossible de se connecter à Ollama")
        return "Erreur: Impossible de se connecter au service Ollama. Vérifiez qu'il est démarré."
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Erreur lors de la requête Ollama: {str(e)}")
        return f"Erreur lors de la génération de la réponse: {str(e)}"
    
    except Exception as e:
        logger.error(f"Erreur inattendue dans llama_service: {str(e)}")
        return "Une erreur inattendue s'est produite."


def check_ollama_health() -> bool:
    """
    Vérifier si Ollama est accessible
    
    Returns:
        True si Ollama est accessible, False sinon
    """
    try:
        ollama_url = f"http://{settings.OLLAMA_HOST}:{settings.OLLAMA_PORT}/api/tags"
        response = requests.get(ollama_url, timeout=5)
        return response.status_code == 200
    except:
        return False


def generate_with_full_context(prompt: str) -> str:
    """
    Générer une réponse avec un contexte complet (pour RAG)
    Llama cherche lui-même dans le contexte fourni
    
    Args:
        prompt: Prompt complet incluant contexte et question
    
    Returns:
        Réponse générée
    """
    try:
        ollama_url = f"http://{settings.OLLAMA_HOST}:{settings.OLLAMA_PORT}/api/generate"
        
        logger.info("🤖 RAG: Envoi du prompt complet à Ollama...")
        logger.info(f"📏 Taille du prompt: {len(prompt)} caractères")
        
        # Payload pour Ollama avec plus de tokens pour RAG
        payload = {
            "model": settings.OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "num_predict": 800  # Plus de tokens pour une réponse complète
            }
        }
        
        response = requests.post(ollama_url, json=payload, timeout=90)
        
        if response.status_code == 200:
            data = response.json()
            generated_text = data.get("response", "")
            
            if generated_text:
                logger.info(f"✅ RAG: Réponse générée: {len(generated_text)} caractères")
                return generated_text.strip()
        
        logger.error(f"❌ RAG: Erreur Ollama - Code {response.status_code}")
        return "Désolé, je n'ai pas pu générer une réponse."
    
    except requests.exceptions.Timeout:
        logger.error("⏱️ RAG: Timeout")
        return "Désolé, la génération a pris trop de temps."
    
    except Exception as e:
        logger.error(f"❌ RAG: Erreur: {str(e)}")
        return "Désolé, une erreur s'est produite."

