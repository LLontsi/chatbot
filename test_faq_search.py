#!/usr/bin/env python3
"""
Script pour tester la recherche dans les FAQ
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import SessionLocal
from app.university_service import search_university_knowledge
from app.university_models import UniversityFAQ

def test_search():
    """Tester la recherche FAQ"""
    
    db = SessionLocal()
    
    try:
        # Vérifier combien de FAQ existent
        total = db.query(UniversityFAQ).count()
        print(f"📊 Total de FAQ dans la base: {total}")
        
        if total == 0:
            print("❌ La base est vide! Lancez: python3 init_faq_simple.py")
            return
        
        # Afficher quelques FAQ
        print("\n📝 Exemples de FAQ:")
        faqs = db.query(UniversityFAQ).limit(5).all()
        for faq in faqs:
            print(f"  • {faq.question[:60]}...")
            print(f"    Mots-clés: {faq.keywords}")
        
        # Tests de recherche
        test_queries = [
            "départements sciences",
            "faculté",
            "inscription",
            "informatique",
            "frais scolarité"
        ]
        
        print("\n🔍 Tests de recherche:\n")
        for query in test_queries:
            print(f"Query: '{query}'")
            results = search_university_knowledge(db, query, limit=3)
            
            if results:
                print(f"  ✅ {len(results)} résultat(s) trouvé(s)")
                for i, result in enumerate(results, 1):
                    print(f"    {i}. {result['question'][:50]}...")
            else:
                print(f"  ❌ Aucun résultat")
            print()
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        db.close()

if __name__ == "__main__":
    test_search()
