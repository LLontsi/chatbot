"""
Script pour initialiser la base de données avec des FAQ sur l'Université de Yaoundé
Usage: python init_university_data.py
"""

import sys
import os

# Ajouter le chemin du projet
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import SessionLocal, engine
from app.university_models import UniversityFAQ, Base

# Créer les tables
print("📦 Création des tables...")
Base.metadata.create_all(bind=engine)
print("✅ Tables créées")

# Données FAQ sur l'Université de Yaoundé
UNIVERSITY_DATA = [
    # ADMISSION
    {
        "category": "admission",
        "question": "Comment s'inscrire à l'Université de Yaoundé 1?",
        "answer": "Pour s'inscrire à l'Université de Yaoundé 1, vous devez : 1) Avoir le BAC ou équivalent, 2) Vous présenter au service de scolarité avec votre relevé de notes, 3) Payer les frais d'inscription (environ 50 000 FCFA), 4) Retirer votre carte d'étudiant.",
        "keywords": "inscription, admission, s'inscrire, scolarité, frais"
    },
    {
        "category": "admission",
        "question": "Quelles sont les conditions d'admission?",
        "answer": "Les conditions d'admission incluent : être titulaire du Baccalauréat ou d'un diplôme équivalent, avoir une moyenne générale d'au moins 10/20, fournir un acte de naissance, un certificat médical, et 4 photos d'identité.",
        "keywords": "admission, conditions, bac, baccalauréat, moyenne, documents"
    },
    {
        "category": "admission",
        "question": "Quel est le calendrier des inscriptions?",
        "answer": "Les inscriptions se déroulent généralement en septembre-octobre pour le premier semestre et en février-mars pour le second semestre. Les dates exactes sont publiées sur le site web de l'université.",
        "keywords": "calendrier, dates, inscriptions, septembre, octobre, février, mars"
    },
    
    # PROGRAMMES
    {
        "category": "programmes",
        "question": "Quelles filières sont disponibles à l'Université de Yaoundé 1?",
        "answer": "L'Université de Yaoundé 1 propose plusieurs filières : Sciences (Mathématiques, Physique, Chimie, Biologie), Lettres et Sciences Humaines, Droit et Sciences Politiques, Sciences Économiques et de Gestion, et l'École Normale Supérieure.",
        "keywords": "filières, programmes, études, sciences, lettres, droit, économie, ENS"
    },
    {
        "category": "programmes",
        "question": "Y a-t-il des programmes de Master?",
        "answer": "Oui, l'Université de Yaoundé 1 propose de nombreux programmes de Master dans toutes les facultés. Après la Licence (Bac+3), vous pouvez poursuivre en Master 1 et Master 2 (Bac+5).",
        "keywords": "master, master 1, master 2, troisième cycle, bac+5"
    },
    {
        "category": "programmes",
        "question": "Est-ce qu'il y a un programme de Doctorat?",
        "answer": "Oui, l'université offre des programmes de Doctorat (PhD) dans plusieurs disciplines. L'admission se fait sur dossier et entretien après l'obtention du Master.",
        "keywords": "doctorat, phd, troisième cycle, recherche"
    },
    
    # SCOLARITÉ
    {
        "category": "scolarite",
        "question": "Combien coûtent les frais de scolarité?",
        "answer": "Les frais de scolarité à l'Université de Yaoundé 1 sont d'environ 50 000 FCFA par an pour les étudiants camerounais. Les étudiants étrangers paient environ 150 000 FCFA par an.",
        "keywords": "frais, scolarité, coût, prix, payer, montant, FCFA"
    },
    {
        "category": "scolarite",
        "question": "Comment obtenir une bourse d'études?",
        "answer": "Les bourses sont accordées par le Ministère de l'Enseignement Supérieur sur critères académiques et sociaux. Les dossiers se déposent en début d'année académique au service de scolarité.",
        "keywords": "bourse, aide financière, ministère, dossier"
    },
    {
        "category": "scolarite",
        "question": "Où se trouve le service de scolarité?",
        "answer": "Le service de scolarité se trouve au bâtiment administratif central, près de l'entrée principale du campus de Ngoa-Ekelle. Ouvert du lundi au vendredi de 8h à 15h.",
        "keywords": "scolarité, bureau, adresse, localisation, Ngoa-Ekelle, horaires"
    },
    
    # CAMPUS
    {
        "category": "campus",
        "question": "Où se trouve l'Université de Yaoundé 1?",
        "answer": "L'Université de Yaoundé 1 est située à Ngoa-Ekelle, un quartier de Yaoundé. Le campus principal est facilement accessible en taxi ou en bus depuis le centre-ville.",
        "keywords": "adresse, localisation, Ngoa-Ekelle, Yaoundé, campus, où"
    },
    {
        "category": "campus",
        "question": "Y a-t-il une bibliothèque sur le campus?",
        "answer": "Oui, l'université dispose d'une bibliothèque centrale bien équipée avec des ouvrages dans toutes les disciplines, des salles de lecture et un accès internet. Ouverte du lundi au samedi.",
        "keywords": "bibliothèque, livres, lecture, documentation, internet"
    },
    {
        "category": "campus",
        "question": "Y a-t-il des résidences universitaires?",
        "answer": "Oui, l'université dispose de cités universitaires à proximité du campus. L'attribution des chambres se fait sur critères sociaux et académiques. Capacité limitée.",
        "keywords": "résidence, cité universitaire, logement, chambre, hébergement"
    },
    {
        "category": "campus",
        "question": "Y a-t-il un restaurant universitaire?",
        "answer": "Oui, il y a un restaurant universitaire (RU) sur le campus qui propose des repas à prix subventionnés pour les étudiants. Petit-déjeuner, déjeuner et dîner disponibles.",
        "keywords": "restaurant, RU, cantine, repas, nourriture, manger"
    },
    
    # CONTACTS
    {
        "category": "contacts",
        "question": "Comment contacter l'administration de l'université?",
        "answer": "Vous pouvez contacter l'administration par téléphone au +237 222 XX XX XX, par email à contact@uy1.cm, ou en vous rendant au service des affaires estudiantines.",
        "keywords": "contact, téléphone, email, administration, joindre"
    },
    {
        "category": "contacts",
        "question": "Y a-t-il un site web de l'université?",
        "answer": "Oui, le site web officiel de l'Université de Yaoundé 1 est www.uy1.cm. Vous y trouverez toutes les informations sur les programmes, inscriptions, et actualités.",
        "keywords": "site web, internet, www, en ligne, information"
    },
    
    # VIE ÉTUDIANTE
    {
        "category": "vie_etudiante",
        "question": "Y a-t-il des activités sportives?",
        "answer": "Oui, l'université dispose d'infrastructures sportives (terrains de football, basketball, volleyball). Des compétitions inter-facultés sont organisées régulièrement.",
        "keywords": "sport, football, basketball, activités, compétition"
    },
    {
        "category": "vie_etudiante",
        "question": "Existe-t-il des associations étudiantes?",
        "answer": "Oui, il existe de nombreuses associations étudiantes : associations de filières, clubs culturels, associations religieuses, et le syndicat des étudiants.",
        "keywords": "association, club, syndicat, organisation étudiante"
    },
    
    # EXAMENS
    {
        "category": "examens",
        "question": "Quand ont lieu les examens?",
        "answer": "Les examens du premier semestre ont lieu en janvier-février, et ceux du second semestre en juin-juillet. Les dates exactes sont affichées dans les facultés.",
        "keywords": "examens, épreuves, tests, dates, session, janvier, juin"
    },
    {
        "category": "examens",
        "question": "Comment consulter les résultats?",
        "answer": "Les résultats sont affichés dans les facultés respectives et peuvent également être consultés en ligne sur le site de l'université avec votre matricule.",
        "keywords": "résultats, notes, consultation, affichage, en ligne"
    },
]


def init_database():
    """Initialiser la base de données avec les FAQ"""
    db = SessionLocal()
    try:
        print("🎓 Initialisation de la base de connaissances de l'Université de Yaoundé 1...")
        
        # Vérifier si des données existent déjà
        existing_count = db.query(UniversityFAQ).count()
        if existing_count > 0:
            print(f"⚠️  La base contient déjà {existing_count} FAQ.")
            response = input("Voulez-vous supprimer et réinitialiser? (oui/non): ")
            if response.lower() in ['oui', 'o', 'yes', 'y']:
                db.query(UniversityFAQ).delete()
                db.commit()
                print("✅ Anciennes données supprimées")
            else:
                print("❌ Initialisation annulée")
                return
        
        # Ajouter les nouvelles FAQ
        count = 0
        for data in UNIVERSITY_DATA:
            faq = UniversityFAQ(
                category=data["category"],
                question=data["question"],
                answer=data["answer"],
                keywords=data.get("keywords", "")
            )
            db.add(faq)
            count += 1
            print(f"✅ Ajouté: {data['question'][:50]}...")
        
        db.commit()
        
        print(f"\n🎉 {count} FAQ ajoutées avec succès!")
        
        # Afficher les catégories
        print(f"\n📊 Catégories disponibles:")
        categories = db.query(UniversityFAQ.category).distinct().all()
        for cat in categories:
            cat_count = db.query(UniversityFAQ).filter(UniversityFAQ.category == cat[0]).count()
            print(f"  - {cat[0]}: {cat_count} FAQ")
        
    except Exception as e:
        print(f"❌ Erreur: {str(e)}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    init_database()
