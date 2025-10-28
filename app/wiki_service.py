import requests
import logging
from typing import Optional

logger = logging.getLogger(__name__)


def search_wikipedia(query: str, language: str = "fr") -> Optional[str]:
    """
    Rechercher du contexte sur Wikipedia
    
    Args:
        query: Requête de recherche
        language: Langue de Wikipedia (par défaut 'fr')
    
    Returns:
        Extrait de Wikipedia ou None si aucun résultat
    """
    try:
        # API Wikipedia pour obtenir un résumé
        url = f"https://{language}.wikipedia.org/api/rest_v1/page/summary/{query}"
        
        # Alternative: utiliser l'API de recherche
        search_url = f"https://{language}.wikipedia.org/w/api.php"
        search_params = {
            "action": "query",
            "format": "json",
            "list": "search",
            "srsearch": query,
            "utf8": 1,
            "srlimit": 1
        }
        
        # Rechercher d'abord pour obtenir le titre exact
        search_response = requests.get(search_url, params=search_params, timeout=5)
        
        # Vérifier si la réponse est vide
        if not search_response.text or len(search_response.text.strip()) == 0:
            logger.warning("Réponse Wikipedia vide")
            return None
        
        try:
            search_data = search_response.json()
        except ValueError as e:
            logger.error(f"Erreur de parsing JSON Wikipedia: {e}")
            return None
        
        if not search_data.get("query", {}).get("search"):
            logger.info(f"Aucun résultat Wikipedia trouvé pour: {query}")
            return None
        
        # Obtenir le titre du premier résultat
        title = search_data["query"]["search"][0]["title"]
        logger.info(f"Titre trouvé sur Wikipedia: {title}")
        
        # Obtenir l'extrait de l'article
        extract_params = {
            "action": "query",
            "format": "json",
            "prop": "extracts",
            "exintro": True,
            "explaintext": True,
            "titles": title
        }
        
        extract_response = requests.get(search_url, params=extract_params, timeout=5)
        extract_data = extract_response.json()
        
        # Extraire le contenu
        pages = extract_data.get("query", {}).get("pages", {})
        for page_id, page_data in pages.items():
            extract = page_data.get("extract", "")
            if extract:
                # Limiter à 500 caractères pour ne pas surcharger le contexte
                context = extract[:500] + "..." if len(extract) > 500 else extract
                logger.info(f"Contexte Wikipedia récupéré: {len(context)} caractères")
                return context
        
        return None
    
    except requests.exceptions.Timeout:
        logger.warning("Timeout lors de la recherche Wikipedia")
        return None
    except requests.exceptions.RequestException as e:
        logger.error(f"Erreur lors de la recherche Wikipedia: {str(e)}")
        return None
    except Exception as e:
        logger.error(f"Erreur inattendue dans wiki_service: {str(e)}")
        return None
