from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class MessageCreate(BaseModel):
    """Schéma pour créer un nouveau message"""
    content: str = Field(..., min_length=1, max_length=5000, description="Contenu du message")


class MessageOut(BaseModel):
    """Schéma pour retourner un message"""
    id: int
    content: str
    sender: str
    created_at: datetime
    
    class Config:
        from_attributes = True  # Permet la conversion depuis les modèles SQLAlchemy


class MessageList(BaseModel):
    """Schéma pour retourner une liste de messages"""
    messages: list[MessageOut]
    total: int
