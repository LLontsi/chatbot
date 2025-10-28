from sqlalchemy.orm import Session
from . import models
from typing import List


def create_message(db: Session, content: str, sender: str) -> models.Message:
    """
    Créer un nouveau message dans la base de données
    
    Args:
        db: Session de base de données
        content: Contenu du message
        sender: Expéditeur ('user' ou 'bot')
    
    Returns:
        Message créé
    """
    db_message = models.Message(content=content, sender=sender)
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message


def get_messages(db: Session, skip: int = 0, limit: int = 100) -> List[models.Message]:
    """
    Récupérer la liste des messages
    
    Args:
        db: Session de base de données
        skip: Nombre de messages à sauter
        limit: Nombre maximum de messages à retourner
    
    Returns:
        Liste des messages
    """
    return db.query(models.Message).order_by(models.Message.created_at.desc()).offset(skip).limit(limit).all()


def get_message_by_id(db: Session, message_id: int) -> models.Message:
    """
    Récupérer un message par son ID
    
    Args:
        db: Session de base de données
        message_id: ID du message
    
    Returns:
        Message trouvé ou None
    """
    return db.query(models.Message).filter(models.Message.id == message_id).first()


def count_messages(db: Session) -> int:
    """
    Compter le nombre total de messages
    
    Args:
        db: Session de base de données
    
    Returns:
        Nombre de messages
    """
    return db.query(models.Message).count()


def delete_all_messages(db: Session) -> int:
    """
    Supprimer tous les messages (utile pour les tests)
    
    Args:
        db: Session de base de données
    
    Returns:
        Nombre de messages supprimés
    """
    count = db.query(models.Message).count()
    db.query(models.Message).delete()
    db.commit()
    return count
