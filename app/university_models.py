from sqlalchemy import Column, Integer, String, Text
from .database import Base


class UniversityFAQ(Base):
    """
    Modèle pour stocker les FAQ de l'Université de Yaoundé
    """
    __tablename__ = "university_faq"
    
    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(100), nullable=False, index=True)  # admission, scolarite, programmes, campus, etc.
    question = Column(Text, nullable=False, index=True)
    answer = Column(Text, nullable=False)
    keywords = Column(Text, nullable=True)  # Mots-clés pour la recherche
    
    def __repr__(self):
        return f"<UniversityFAQ(id={self.id}, category={self.category})>"
