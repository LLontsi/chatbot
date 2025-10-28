from sqlalchemy.orm import Session
from sqlalchemy import or_, func
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)


def search_university_knowledge(db: Session, query: str, limit: int = 3) -> List[dict]:
    """
    Rechercher dans la base de connaissances de l'université
    
    Args:
        db: Session de base de données
        query: Question de l'utilisateur
        limit: Nombre maximum de résultats
    
    Returns:
        Liste de FAQ pertinentes
    """
    try:
        from .university_models import UniversityFAQ
        
        # Extraire les mots-clés de la requête (ignorer les mots courts)
        keywords = [word.lower() for word in query.split() if len(word) > 3]
        
        if not keywords:
            logger.info("Aucun mot-clé significatif trouvé dans la requête")
            return []
        
        logger.info(f"Recherche avec les mots-clés: {keywords}")
        
        # Rechercher dans les questions, réponses et mots-clés
        results = []
        seen_ids = set()
        
        for keyword in keywords:
            matches = db.query(UniversityFAQ).filter(
                or_(
                    func.lower(UniversityFAQ.question).contains(keyword),
                    func.lower(UniversityFAQ.answer).contains(keyword),
                    func.lower(UniversityFAQ.keywords).contains(keyword),
                    func.lower(UniversityFAQ.category).contains(keyword)
                )
            ).all()
            
            for match in matches:
                if match.id not in seen_ids:
                    seen_ids.add(match.id)
                    results.append({
                        "category": match.category,
                        "question": match.question,
                        "answer": match.answer
                    })
        
        logger.info(f"Trouvé {len(results)} résultats dans la base de connaissances")
        return results[:limit]
    
    except Exception as e:
        logger.error(f"Erreur lors de la recherche dans la base de connaissances: {str(e)}")
        import traceback
        traceback.print_exc()
        return []


def add_university_faq(db: Session, category: str, question: str, answer: str, keywords: str = None):
    """
    Ajouter une nouvelle FAQ à la base de connaissances
    
    Args:
        db: Session de base de données
        category: Catégorie (admission, scolarite, programmes, etc.)
        question: Question
        answer: Réponse
        keywords: Mots-clés optionnels séparés par des virgules
    """
    from .university_models import UniversityFAQ
    
    faq = UniversityFAQ(
        category=category,
        question=question,
        answer=answer,
        keywords=keywords
    )
    db.add(faq)
    db.commit()
    db.refresh(faq)
    return faq


def get_all_categories(db: Session) -> List[str]:
    """Récupérer toutes les catégories disponibles"""
    from .university_models import UniversityFAQ
    
    categories = db.query(UniversityFAQ.category).distinct().all()
    return [cat[0] for cat in categories]


def get_faqs_by_category(db: Session, category: str) -> List[dict]:
    """Récupérer toutes les FAQ d'une catégorie"""
    from .university_models import UniversityFAQ
    
    faqs = db.query(UniversityFAQ).filter(
        UniversityFAQ.category == category
    ).all()
    
    return [{
        "id": faq.id,
        "question": faq.question,
        "answer": faq.answer,
        "keywords": faq.keywords
    } for faq in faqs]
