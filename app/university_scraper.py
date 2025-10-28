import requests
from bs4 import BeautifulSoup
import logging
from typing import Optional, List, Dict
import re

logger = logging.getLogger(__name__)

# Sites officiels de l'Université de Yaoundé 1
UNIVERSITY_SITES = [
    "https://uy1.cm",
    "https://uy1.uninet.cm",
    "http://www.uy1.uninet.cm"
]

# Headers pour simuler un navigateur réel et éviter le blocage
BROWSER_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
    'Cache-Control': 'max-age=0',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none',
    'Sec-Fetch-User': '?1'
}


def search_on_university_website(query: str, max_results: int = 3) -> List[Dict[str, str]]:
    """
    Rechercher des informations sur les sites officiels de l'Université de Yaoundé 1
    
    Args:
        query: Requête de recherche
        max_results: Nombre maximum de résultats
    
    Returns:
        Liste de résultats avec titre, contenu et URL
    """
    results = []
    
    for site_url in UNIVERSITY_SITES:
        try:
            logger.info(f"Recherche sur {site_url}...")
            
            # Tenter de récupérer la page d'accueil avec headers
            response = requests.get(
                site_url, 
                timeout=10, 
                verify=False, 
                headers=BROWSER_HEADERS,
                allow_redirects=True
            )
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extraire le contenu pertinent
                content = extract_relevant_content(soup, query)
                
                if content:
                    results.append({
                        "source": site_url,
                        "title": f"Information depuis {site_url}",
                        "content": content,
                        "url": site_url
                    })
                    logger.info(f"✅ Contenu trouvé sur {site_url}")
                    
                    if len(results) >= max_results:
                        break
            else:
                logger.warning(f"Code HTTP {response.status_code} pour {site_url}")
        
        except requests.exceptions.Timeout:
            logger.warning(f"Timeout sur {site_url}")
            continue
        
        except Exception as e:
            logger.error(f"Erreur lors de l'accès à {site_url}: {str(e)}")
            continue
    
    return results


def extract_relevant_content(soup: BeautifulSoup, query: str) -> Optional[str]:
    """
    Extraire le contenu pertinent d'une page en fonction de la requête
    
    Args:
        soup: Objet BeautifulSoup de la page
        query: Requête de recherche
    
    Returns:
        Contenu pertinent ou None
    """
    try:
        # Mots-clés de la requête (en minuscules)
        keywords = query.lower().split()
        
        # Chercher dans les paragraphes, articles, divs de contenu
        content_tags = soup.find_all(['p', 'article', 'div', 'section', 'li'])
        
        relevant_texts = []
        
        for tag in content_tags:
            text = tag.get_text(strip=True)
            
            # Vérifier si le texte contient des mots-clés
            if any(keyword in text.lower() for keyword in keywords) and len(text) > 50:
                relevant_texts.append(text)
                
                # Limiter à 3 paragraphes pertinents
                if len(relevant_texts) >= 3:
                    break
        
        if relevant_texts:
            # Combiner et limiter la longueur
            combined = "\n\n".join(relevant_texts)
            return combined[:1000] + "..." if len(combined) > 1000 else combined
        
        # Si pas de contenu pertinent, retourner un résumé de la page
        return extract_page_summary(soup)
    
    except Exception as e:
        logger.error(f"Erreur lors de l'extraction du contenu: {str(e)}")
        return None


def extract_page_summary(soup: BeautifulSoup) -> Optional[str]:
    """
    Extraire un résumé général de la page
    
    Args:
        soup: Objet BeautifulSoup de la page
    
    Returns:
        Résumé de la page
    """
    try:
        # Chercher les éléments principaux
        main_content = []
        
        # Titre de la page
        title = soup.find('title')
        if title:
            main_content.append(f"Titre: {title.get_text(strip=True)}")
        
        # Description meta
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        if meta_desc and meta_desc.get('content'):
            main_content.append(f"Description: {meta_desc['content']}")
        
        # Premier gros paragraphe
        paragraphs = soup.find_all('p', limit=5)
        for p in paragraphs:
            text = p.get_text(strip=True)
            if len(text) > 100:
                main_content.append(text)
                break
        
        if main_content:
            return "\n\n".join(main_content)[:800]
        
        return None
    
    except Exception as e:
        logger.error(f"Erreur lors de l'extraction du résumé: {str(e)}")
        return None


def search_specific_page(page_path: str, site_url: str = "https://uy1.cm") -> Optional[str]:
    """
    Rechercher sur une page spécifique du site
    
    Args:
        page_path: Chemin de la page (ex: /admission, /programmes)
        site_url: URL de base du site
    
    Returns:
        Contenu de la page ou None
    """
    try:
        full_url = f"{site_url}{page_path}"
        logger.info(f"Accès à {full_url}")
        
        response = requests.get(
            full_url, 
            timeout=10, 
            verify=False, 
            headers=BROWSER_HEADERS,
            allow_redirects=True
        )
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extraire tout le contenu textuel
            main_content = soup.find('main') or soup.find('article') or soup.find('body')
            
            if main_content:
                text = main_content.get_text(separator="\n", strip=True)
                # Nettoyer le texte
                text = re.sub(r'\n\s*\n', '\n\n', text)  # Supprimer les lignes vides multiples
                return text[:2000] + "..." if len(text) > 2000 else text
        else:
            logger.warning(f"Code HTTP {response.status_code} pour {full_url}")
        
        return None
    
    except Exception as e:
        logger.error(f"Erreur lors de l'accès à {page_path}: {str(e)}")
        return None


def get_admission_info() -> Optional[str]:
    """Récupérer les informations sur l'admission"""
    pages = ["/admission", "/inscription", "/scolarite", "/etudiant"]
    
    for page in pages:
        content = search_specific_page(page)
        if content:
            return content
    
    return None


def get_programs_info() -> Optional[str]:
    """Récupérer les informations sur les programmes"""
    pages = ["/programmes", "/formations", "/filieres", "/facultes"]
    
    for page in pages:
        content = search_specific_page(page)
        if content:
            return content
    
    return None


def get_contact_info() -> Optional[str]:
    """Récupérer les informations de contact"""
    pages = ["/contact", "/nous-contacter", "/about"]
    
    for page in pages:
        content = search_specific_page(page)
        if content:
            return content
    
    return None


def smart_university_search(query: str) -> Optional[str]:
    """
    Recherche intelligente qui essaie d'abord les pages spécifiques
    avant de faire une recherche générale
    
    Args:
        query: Question de l'utilisateur
    
    Returns:
        Contenu pertinent depuis le site web
    """
    query_lower = query.lower()
    
    logger.info(f"🔍 smart_university_search appelé avec: '{query}'")
    
    # Déterminer le type de question
    if any(word in query_lower for word in ["inscription", "inscrire", "admission", "s'inscrire"]):
        logger.info("📋 Détection: Question sur l'admission")
        content = get_admission_info()
        if content:
            logger.info(f"✅ Contenu admission trouvé: {len(content)} caractères")
            return f"📋 Informations sur l'admission depuis le site officiel:\n\n{content}"
        else:
            logger.info("⚠️ Aucun contenu admission trouvé")
    
    elif any(word in query_lower for word in ["programme", "filière", "formation", "master", "licence", "département"]):
        logger.info("📚 Détection: Question sur les programmes")
        content = get_programs_info()
        if content:
            logger.info(f"✅ Contenu programmes trouvé: {len(content)} caractères")
            return f"📚 Informations sur les programmes depuis le site officiel:\n\n{content}"
        else:
            logger.info("⚠️ Aucun contenu programmes trouvé")
    
    elif any(word in query_lower for word in ["contact", "téléphone", "email", "joindre"]):
        logger.info("📞 Détection: Question sur les contacts")
        content = get_contact_info()
        if content:
            logger.info(f"✅ Contenu contacts trouvé: {len(content)} caractères")
            return f"📞 Informations de contact depuis le site officiel:\n\n{content}"
        else:
            logger.info("⚠️ Aucun contenu contacts trouvé")
    
    # Recherche générale sur les sites
    logger.info("🌐 Recherche générale sur les sites de l'université")
    results = search_on_university_website(query, max_results=2)
    
    if results:
        logger.info(f"✅ {len(results)} résultat(s) trouvé(s) sur les sites")
        combined_content = []
        for result in results:
            combined_content.append(f"Source: {result['source']}\n{result['content']}")
        
        return "🌐 Informations depuis les sites officiels de l'Université:\n\n" + "\n\n---\n\n".join(combined_content)
    
    logger.info("⚠️ Aucun résultat du scraping web")
    return None
