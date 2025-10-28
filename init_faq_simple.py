#!/usr/bin/env python3
"""
Script simple pour initialiser la base FAQ
Usage: python init_faq_simple.py
"""

import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

print("🚀 Démarrage de l'initialisation...")

try:
    from app.database import SessionLocal
    from app.university_models import UniversityFAQ, Base
    from app.database import engine
    print("✅ Modules importés avec succès")
except Exception as e:
    print(f"❌ Erreur d'import: {e}")
    sys.exit(1)

try:
    print("📦 Création de la table university_faq...")
    Base.metadata.create_all(bind=engine)
    print("✅ Table créée")
except Exception as e:
    print(f"❌ Erreur lors de la création de la table: {e}")
    sys.exit(1)

FAQ_DATA = [
    # === Rectorat ===
    ("rectorat", "Qui est le recteur actuel de l'Université de Yaoundé I?",
     "Le Recteur de l'Université de Yaoundé I est le Professeur Rémy Magloire Etoua.",
     "recteur,UY1,administration"),
    
    ("rectorat", "Quels sont les vice-recteurs actuels de l'Université de Yaoundé I?",
     "- Vice-Recteur chargé des Enseignements : Professeur Jean Njoya\n"
     "- Vice-Recteur chargé de la Coopération : Professeur Edmond Biloa\n"
     "- Vice-Recteur chargé du Contrôle Interne : Professeur Stéphane Ngwanza\n"
     "- Secrétaire Générale : Mme Christiane Ewane",
     "vice-recteur,UY1,administration"),

    ("rectorat", "Qui sont les responsables des services centraux?",
     "- Direction des Affaires Administratives et Financières (DAAF) : Mme Solange Abate Edi'i\n"
     "- Direction du Centre des Oeuvres Universitaires (DCOU) : Dr. Socrates Ntyam Ondo",
     "services,centrale,administration"),

    # === Facultés et Doyens ===
    ("facultes", "Qui sont les doyens des principales facultés de l'Université de Yaoundé I?",
     "- Faculté des Sciences : Professeur Luc Calvin Owono Owono\n"
     "- Faculté de Médecine : Professeur Esther Ngo Um\n"
     "- Faculté des Lettres : Professeur Rodolphine Sylvie Ndogmo",
     "doyen,faculté,UY1,administration"),

    ("administration", "Qui est le doyen de la Faculté des Sciences?",
     "Le Doyen de la Faculté des Sciences de l'Université de Yaoundé 1 est le Pr OWONO OWONO Luc Calvin, Professeur.",
     "doyen,faculté,sciences,administration"),

    ("administration", "Qui sont les vice-doyens de la Faculté des Sciences?",
     "Les trois vice-doyens sont : Pr NDJIGUI Paul-Désiré (Programmation et Suivi Académique), "
     "Pr NYEGUE Maximilienne Ascension (Scolarité et Suivi des Étudiants), "
     "Pr NOUNDJEU Pierre (Recherche et Coopération).",
     "vice-doyen,faculté,sciences,administration"),

    ("administration", "Quelle est la structure administrative de la Faculté des Sciences?",
     "La structure comprend : le Doyen, 3 vice-doyens, une Assemblée de Faculté, un Conseil de Faculté, "
     "une Division administrative et financière, et une Division des affaires académiques.",
     "structure,administration,faculté,sciences"),

    # === Départements ===
    ("departements", "Quels sont les départements de la Faculté des Sciences?",
     "Biochimie, Biologie et Physiologie Animales, Biologie et Physiologie Végétales, Chimie Inorganique, "
     "Chimie Organique, Informatique, Mathématiques, Microbiologie, Physique, Sciences de la Terre et de l'Univers, Service des Langues",
     "départements,sciences,faculté"),

    ("departements", "Qui sont les chefs de départements à la Faculté des Sciences?",
     "- Biochimie : Professeur Paul Moundipa Fewou\n"
     "- Biologie et Physiologie Animales : Professeur Charles Félix Bilong Bilong (†)\n"
     "- Biologie et Physiologie Végétales : Professeur Zachée Ambang\n"
     "- Chimie Inorganique : Maître de Conférences Julius Nsame Ndi\n"
     "- Chimie Organique : Professeur Emmanuel Dieudonné Pegnyemb\n"
     "- Énergies Renouvelables : Maître de Conférences Bertrand Bodo\n"
     "- Informatique : Chargé de Cours Halidou Aminou\n"
     "- Mathématiques : Professeur Raoul Domingo Ayissi\n"
     "- Microbiologie : Professeur Jean Justin Essia Ngang\n"
     "- Physique : Professeur Jean Marie Bienvenu Ndjaka\n"
     "- Sciences de la Terre et de l'Univers : Professeur Paul Désiré Ndjigui\n"
     "- Service des Langues : Chargé de Cours Paul Fonkoua",
     "chefs,départements,sciences,faculté"),

    # === Clubs par Département ===
    ("clubs", "Où se trouve le club de Mathématiques?",
     "Le club de Mathématiques se situe à l'amphi 502.",
     "club,mathématiques,amphi,502,localisation"),

    ("clubs", "Où se trouvent les clubs de Biochimie, Biologie Animale, Biologie Végétale, Chimie Inorganique, Chimie Organique, Physique et Microbiologie?",
     "Ces clubs se situent aux amphis 1001 et 1002.",
     "clubs,départements,amphi,1001,1002,localisation"),

    ("clubs", "Où se trouve le club d'Informatique (COMSAS)?",
     "Le club COMSAS (Computer Science Association) se situe derrière la salle 502.",
     "COMSAS,club,informatique,localisation,502"),

    ("clubs", "Quels sont les clubs disponibles par département à la Faculté des Sciences?",
     "- Club Mathématiques : amphi 502\n"
     "- Club COMSAS (Informatique) : derrière la salle 502\n"
     "- Club Biochimie : amphi 1001/1002\n"
     "- Club Biologie Animale : amphi 1001/1002\n"
     "- Club Biologie Végétale : amphi 1001/1002\n"
     "- Club Chimie Inorganique : amphi 1001/1002\n"
     "- Club Chimie Organique : amphi 1001/1002\n"
     "- Club Physique : amphi 1001/1002\n"
     "- Club Microbiologie : amphi 1001/1002",
     "clubs,départements,localisation,sciences"),

    ("clubs", "Quel est le rôle des clubs départementaux?",
     "Les clubs départementaux facilitent l'entraide académique entre étudiants du même département, "
     "organisent des ateliers et séminaires spécialisés, aident aux projets pratiques, "
     "et représentent les étudiants du département.",
     "clubs,rôle,départements,étudiants"),

    # === AEFAS (Association des Étudiants) ===
    ("associations", "Qu'est-ce que l'AEFAS?",
     "L'AEFAS (Association des Étudiants de la Faculté des Sciences) est l'association principale des étudiants. "
     "Elle est à une échelle plus grande qu'un club et organise les élections des délégués et des présidents de clubs. "
     "Elle est dirigée par un président élu et se situe près de l'amphi 350.",
     "AEFAS,association,étudiants,élections,délégués"),

    ("associations", "Quelle est la différence entre l'AEFAS et les clubs?",
     "L'AEFAS est l'association générale des étudiants de toute la Faculté des Sciences. "
     "Elle organise les élections, coordonne les clubs, et représente tous les étudiants. "
     "Les clubs sont spécifiques à chaque département et se concentrent sur l'entraide académique.",
     "AEFAS,clubs,différence,association"),

    ("associations", "Où se trouve l'AEFAS?",
     "L'AEFAS se situe près de l'amphi 350.",
     "AEFAS,localisation,amphi,350"),

    ("associations", "Qui dirige l'AEFAS?",
     "L'AEFAS est dirigée par un président élu par les étudiants de la Faculté des Sciences.",
     "AEFAS,président,direction,élection"),

    # === Orientation et Aide ===
    ("orientation", "Où puis-je trouver de l'aide si je ne trouve pas l'information que je cherche?",
     "Si vous ne trouvez pas l'information recherchée, vous pouvez vous adresser :\n"
     "1. Au club de votre département (voir leurs localisations)\n"
     "2. À l'AEFAS (près de l'amphi 350) qui coordonne toutes les associations étudiantes\n"
     "3. Au service de scolarité de votre faculté",
     "aide,orientation,clubs,AEFAS,scolarité"),

    ("orientation", "Comment contacter mon club départemental?",
     "Rendez-vous à la localisation de votre club pendant les heures d'ouverture :\n"
     "- Club Mathématiques : amphi 502\n"
     "- Club Informatique (COMSAS) : derrière la salle 502\n"
     "- Autres clubs : amphis 1001 et 1002\n"
     "Vous pouvez également passer par l'AEFAS (amphi 350) pour obtenir les contacts.",
     "clubs,contact,localisation,AEFAS"),

    ("orientation", "À qui m'adresser pour des questions spécifiques à mon département?",
     "Pour des questions spécifiques à votre département, adressez-vous d'abord à votre club départemental. "
     "Le club pourra vous orienter vers les bonnes personnes ou ressources. "
     "Si le club ne peut pas vous aider, contactez l'AEFAS (amphi 350) ou le secrétariat de votre département.",
     "département,questions,club,AEFAS,orientation"),

    # === Clubs COMSAS (déjà existant, modifié) ===
    ("clubs", "Quelles sont les activités du club informatique COMSAS?",
     "COMSAS organise ateliers de programmation, formations en IA, cybersécurité, développement web, "
     "et aide aux projets étudiants. Le club se trouve derrière la salle 502.",
     "COMSAS,club,programmation,IA,cybersécurité,informatique"),

    # === Formations et Admission ===
    ("programmes", "Quelles filières sont disponibles?",
     "Sciences, Lettres, Droit, Économie, École Normale Supérieure",
     "filières,programmes,études"),

    ("programmes", "Y a-t-il des programmes de Master?",
     "Oui, Master 1 et Master 2 après Licence (Bac+3 et Bac+5).",
     "master,troisième cycle"),

    ("admission", "Comment s'inscrire à l'Université de Yaoundé 1?",
     "Avoir le BAC, se présenter au service de scolarité, payer 50 000 FCFA, retirer la carte étudiant.",
     "inscription,admission,scolarité"),

    ("admission", "Quelles sont les conditions d'admission?",
     "BAC ou équivalent, moyenne 10/20, acte de naissance, certificat médical, 4 photos.",
     "admission,conditions,bac"),

    # === Vie étudiante ===
    ("vie_etudiante", "Comment se déroule la vie étudiante à l'Université de Yaoundé I?",
     "Activités scientifiques, culturelles et sportives. Les étudiants rejoignent les clubs départementaux "
     "et participent aux activités organisées par l'AEFAS.",
     "vie,étudiante,clubs,activités,AEFAS"),

    ("vie_etudiante", "Y a-t-il des activités sportives?",
     "Oui, infrastructures pour football, basketball, volleyball. Compétitions inter-facultés.",
     "sport,activités,étudiantes"),

    # === Historique et Missions ===
    ("histoire", "Quelle est l'histoire de l'Université de Yaoundé I?",
     "Héritière de l'Université fédérale du Cameroun (1962). Restructurée en 1993 en UY1 et UY2.",
     "histoire,UY1,université"),

    ("missions", "Quelles sont les missions principales de l'Université de Yaoundé I?",
     "Formation, recherche scientifique et service à la communauté. Développement national et continental.",
     "missions,UY1,objectifs"),

    # === Contacts ===
    ("contacts", "Comment contacter l'Université de Yaoundé I?",
     "Adresse : Ngoa-Ekélé, Yaoundé, Cameroun. Téléphone : +237 222 22 10 80. Email : contact@uy1.cm. Site : www.uy1.cm",
     "contacts,téléphone,email,site"),
]

db = SessionLocal()
try:
    print("\n🎓 Ajout des FAQ...")
    count_existing = db.query(UniversityFAQ).count()
    if count_existing > 0:
        print(f"✅ {count_existing} FAQ déjà présentes - pas de réinitialisation")
        db.close()
        sys.exit(0)
    
    added = 0
    for category, question, answer, keywords in FAQ_DATA:
        faq = UniversityFAQ(
            category=category,
            question=question,
            answer=answer,
            keywords=keywords
        )
        db.add(faq)
        added += 1
        print(f"  ✅ {question[:50]}...")
    
    db.commit()
    print(f"\n🎉 {added} FAQ ajoutées avec succès!")

    print("\n📊 Statistiques par catégorie:")
    categories = db.query(UniversityFAQ.category).distinct().all()
    for (cat,) in categories:
        count = db.query(UniversityFAQ).filter(UniversityFAQ.category == cat).count()
        print(f"  • {cat:20s}: {count} FAQ")
    
    total = db.query(UniversityFAQ).count()
    print(f"\n📌 Total: {total} FAQ dans la base")

except Exception as e:
    print(f"❌ Erreur: {e}")
    import traceback
    traceback.print_exc()
    db.rollback()
finally:
    db.close()

print("\n✨ Terminé!")
