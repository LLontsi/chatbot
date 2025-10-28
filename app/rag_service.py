"""
Service RAG (Retrieval-Augmented Generation) Intelligent
Recherche uniquement les FAQ pertinentes pour optimiser les performances
"""

import logging
from typing import Optional, List, Dict
from sqlalchemy.orm import Session

logger = logging.getLogger(__name__)


def get_all_faqs_as_context(db: Session) -> str:
    """
    Récupérer TOUTES les FAQ et les formater pour Llama
    
    Args:
        db: Session de base de données
    
    Returns:
        Contexte formaté avec toutes les FAQ
    """
    try:
        from .university_models import UniversityFAQ
        
        # Récupérer toutes les FAQ
        all_faqs = db.query(UniversityFAQ).all()
        
        if not all_faqs:
            logger.warning("Aucune FAQ disponible dans la base")
            return ""
        
        # Formater pour Llama
        context = "📚 BASE DE CONNAISSANCES DE L'UNIVERSITÉ DE YAOUNDÉ 1\n"
        context += "=" * 60 + "\n\n"
        
        # Grouper par catégorie
        categories = {}
        for faq in all_faqs:
            if faq.category not in categories:
                categories[faq.category] = []
            categories[faq.category].append(faq)
        
        # Formater par catégorie
        for category, faqs in sorted(categories.items()):
            context += f"\n📂 CATÉGORIE: {category.upper()}\n"
            context += "-" * 60 + "\n"
            
            for faq in faqs:
                context += f"\nQ: {faq.question}\n"
                context += f"R: {faq.answer}\n"
            
            context += "\n"
        
        logger.info(f"✅ Contexte RAG créé: {len(all_faqs)} FAQ, {len(context)} caractères")
        
        return context
    
    except Exception as e:
        logger.error(f"Erreur lors de la création du contexte RAG: {str(e)}")
        return ""


def generate_rag_prompt(user_question: str, full_context: str) -> str:
    """
    Créer un prompt optimisé pour que Llama cherche dans le contexte
    
    Args:
        user_question: Question de l'utilisateur
        full_context: Toutes les FAQ
    
    Returns:
        Prompt formaté
    """
    prompt = f"""Tu es un assistant virtuel de l'Université de Yaoundé 1.

CONTEXTE - BASE DE CONNAISSANCES:
{full_context}

INSTRUCTIONS:
1. Lis attentivement la question de l'utilisateur
2. Cherche dans la base de connaissances ci-dessus les informations pertinentes
3. Si tu trouves des informations pertinentes, réponds en utilisant ces informations
4. Si tu ne trouves pas d'informations, dis-le clairement et propose une alternative

QUESTION DE L'UTILISATEUR:
{user_question}

RÉPONSE (réponds de manière naturelle et professionnelle):"""
    
    return prompt


def generate_rag_prompt_with_fallback(user_question: str, full_context: str) -> str:
    """
    Créer un prompt RAG qui permet à Llama d'utiliser ses connaissances générales
    si la base de données n'a pas la réponse
    
    Args:
        user_question: Question de l'utilisateur
        full_context: Toutes les FAQ
    
    Returns:
        Prompt formaté avec fallback sur connaissances générales
    """
    prompt = f"""Tu es un assistant virtuel intelligent de l'Université de Yaoundé 1.

CONTEXTE - BASE DE CONNAISSANCES DE L'UNIVERSITÉ:
{full_context}

INSTRUCTIONS IMPORTANTES:
1. Lis attentivement la question de l'utilisateur
2. Cherche d'abord dans la base de connaissances ci-dessus les informations pertinentes
3. Si tu trouves des informations pertinentes dans la base, utilise-les en priorité pour répondre
4. Si la base de connaissances ne contient pas la réponse:
   - NE DIS PAS simplement "je ne sais pas" ou "ce n'est pas dans la base"
   - Utilise tes connaissances générales pour répondre à la question
   - Réponds de manière complète et précise en utilisant tes propres connaissances
   - Tu peux mentionner que cette information n'est pas dans la base universitaire, mais fournis quand même une réponse complète

EXEMPLE:
Question: "Quelle est la définition de réseau informatique?"
Si ce n'est pas dans la base: Tu dois quand même répondre en expliquant ce qu'est un réseau informatique en utilisant tes connaissances générales.

QUESTION DE L'UTILISATEUR:
{user_question}

RÉPONSE (réponds de manière naturelle, complète et professionnelle):"""
    
    return prompt


def search_with_llama_rag(db: Session, user_question: str, llama_service) -> Optional[str]:
    """
    Utiliser Llama pour chercher dans toutes les FAQ (RAG)
    
    Args:
        db: Session de base de données
        user_question: Question de l'utilisateur
        llama_service: Service Llama pour générer la réponse
    
    Returns:
        Réponse de Llama ou None
    """
    try:
        logger.info("🔍 RAG: Récupération de toutes les FAQ...")
        
        # Récupérer toutes les FAQ
        full_context = get_all_faqs_as_context(db)
        
        if not full_context:
            logger.warning("⚠️ Aucun contexte FAQ disponible pour RAG")
            return None
        
        # Créer le prompt
        prompt = generate_rag_prompt(user_question, full_context)
        
        logger.info(f"🤖 RAG: Envoi à Llama avec {len(full_context)} caractères de contexte")
        
        # Générer la réponse avec Llama
        # Note: cette fonction doit être adaptée selon votre llama_service
        response = llama_service.generate_with_context(prompt)
        
        logger.info("✅ RAG: Réponse générée avec succès")
        
        return response
    
    except Exception as e:
        logger.error(f"❌ Erreur RAG: {str(e)}")
        return None


def format_relevant_faqs(faqs: List[Dict]) -> str:
    """
    Formater les FAQ pertinentes pour le contexte
    
    Args:
        faqs: Liste des FAQ pertinentes
    
    Returns:
        Contexte formaté
    """
    if not faqs:
        return ""
    
    context = ""
    for i, faq in enumerate(faqs, 1):
        context += f"\nQ{i}: {faq['question']}\n"
        context += f"R{i}: {faq['answer']}\n"
    
    return context


def generate_smart_rag_prompt(user_question: str, relevant_faqs: List[Dict]) -> str:
    """
    Créer un prompt intelligent et naturel avec Skuix IA
    
    Args:
        user_question: Question de l'utilisateur
        relevant_faqs: Liste des FAQ pertinentes (max 10)
    
    Returns:
        Prompt formaté naturellement
    """
    
    if relevant_faqs:
        # Question liée à l'université - utiliser les FAQ
        faq_context = format_relevant_faqs(relevant_faqs)
        
        prompt = f"""Tu es Skuix IA, un assistant intelligent et professionnel.

INFORMATIONS PERTINENTES:
{faq_context}

QUESTION DE L'UTILISATEUR:
{user_question}

INSTRUCTIONS IMPORTANTES:
1. Réponds de manière naturelle et directe
2. Utilise les informations ci-dessus si elles sont pertinentes pour répondre
3. Ne mentionne JAMAIS "base de connaissances", "j'ai recherché", "selon mes sources"
4. Ne parle JAMAIS de ton processus interne
5. Sois concis, clair et professionnel
6. Si les informations ci-dessus ne suffisent pas, utilise tes connaissances générales pour compléter

RÉPONSE (réponds directement et naturellement):"""
    
    else:
        # Question générale - utiliser connaissances générales uniquement
        prompt = f"""Tu es Skuix IA, un assistant intelligent et professionnel.

QUESTION DE L'UTILISATEUR:
{user_question}

INSTRUCTIONS IMPORTANTES:
1. Réponds directement avec tes connaissances générales
2. Sois naturel, concis et professionnel
3. Ne mentionne JAMAIS tes sources ou ton processus interne
4. Fournis une réponse complète et utile

RÉPONSE (réponds directement et naturellement):"""
    
    return prompt
