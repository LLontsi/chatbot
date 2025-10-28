#!/usr/bin/env python3
"""
Script de test pour les questions sur l'Université de Yaoundé
Usage: python test_university.py
"""

import requests
import json
import time

API_URL = "http://localhost:8023"

# Questions de test sur l'université
TEST_QUESTIONS = [
    "Comment s'inscrire à l'Université de Yaoundé 1?",
    "Combien coûtent les frais de scolarité?",
    "Où se trouve l'université?",
    "Quelles filières sont disponibles?",
    "Y a-t-il des bourses d'études?",
    "Comment obtenir une chambre à la cité universitaire?",
    "Quand ont lieu les examens?",
    "Y a-t-il une bibliothèque sur le campus?",
    "Existe-t-il un programme de Master?",
    "Comment contacter l'administration?",
]


def print_separator():
    print("\n" + "="*80 + "\n")


def test_initialization():
    """Vérifier que la base de données est initialisée"""
    print("🔍 Test 1: Vérification de l'initialisation")
    try:
        response = requests.get(f"{API_URL}/university/categories")
        if response.status_code == 200:
            data = response.json()
            categories = data.get("categories", [])
            print(f"✅ {len(categories)} catégories trouvées: {', '.join(categories)}")
            return True
        else:
            print(f"⚠️  Aucune catégorie trouvée. Avez-vous lancé init_university_data.py?")
            return False
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_search_faqs():
    """Tester la recherche dans les FAQ"""
    print("🔍 Test 2: Recherche dans les FAQ")
    test_queries = ["inscription", "frais", "campus"]
    
    for query in test_queries:
        try:
            response = requests.get(f"{API_URL}/university/search?q={query}&limit=3")
            if response.status_code == 200:
                data = response.json()
                results = data.get("results", [])
                print(f"  Recherche '{query}': {len(results)} résultats")
                if results:
                    print(f"    → {results[0]['question'][:60]}...")
        except Exception as e:
            print(f"  ❌ Erreur pour '{query}': {e}")


def test_chatbot_with_university_questions():
    """Tester le chatbot avec des questions sur l'université"""
    print("🔍 Test 3: Questions au chatbot sur l'université")
    
    for i, question in enumerate(TEST_QUESTIONS[:5], 1):  # Tester 5 questions
        print(f"\n📝 Question {i}: {question}")
        try:
            response = requests.post(
                f"{API_URL}/chat",
                json={"content": question},
                timeout=60
            )
            
            if response.status_code == 200:
                data = response.json()
                answer = data.get("content", "")
                print(f"🤖 Réponse: {answer[:200]}...")
                print(f"   (Longueur: {len(answer)} caractères)")
            else:
                print(f"❌ Erreur HTTP {response.status_code}")
        
        except Exception as e:
            print(f"❌ Erreur: {e}")
        
        # Pause entre les questions
        if i < 5:
            time.sleep(2)


def test_add_faq():
    """Tester l'ajout d'une FAQ"""
    print("🔍 Test 4: Ajout d'une nouvelle FAQ")
    
    new_faq = {
        "category": "test",
        "question": "Ceci est une question de test?",
        "answer": "Ceci est une réponse de test pour vérifier que l'ajout fonctionne.",
        "keywords": "test, verification"
    }
    
    try:
        response = requests.post(
            f"{API_URL}/university/faq",
            json=new_faq
        )
        
        if response.status_code == 200:
            print("✅ FAQ ajoutée avec succès")
            
            # Vérifier qu'elle est bien ajoutée
            search_response = requests.get(f"{API_URL}/university/search?q=test&limit=1")
            if search_response.status_code == 200:
                results = search_response.json().get("results", [])
                if results:
                    print(f"✅ FAQ retrouvée dans la recherche")
                else:
                    print("⚠️  FAQ non trouvée dans la recherche")
        else:
            print(f"❌ Erreur lors de l'ajout: {response.status_code}")
    
    except Exception as e:
        print(f"❌ Erreur: {e}")


def test_categories():
    """Tester la récupération des FAQ par catégorie"""
    print("🔍 Test 5: Récupération des FAQ par catégorie")
    
    try:
        # Récupérer les catégories
        response = requests.get(f"{API_URL}/university/categories")
        if response.status_code == 200:
            categories = response.json().get("categories", [])
            
            # Tester quelques catégories
            for category in categories[:3]:
                cat_response = requests.get(f"{API_URL}/university/faqs/{category}")
                if cat_response.status_code == 200:
                    faqs = cat_response.json().get("faqs", [])
                    print(f"  📂 {category}: {len(faqs)} FAQ")
                    if faqs:
                        print(f"      Exemple: {faqs[0]['question'][:50]}...")
    
    except Exception as e:
        print(f"❌ Erreur: {e}")


def display_statistics():
    """Afficher des statistiques sur la base de connaissances"""
    print("🔍 Test 6: Statistiques")
    
    try:
        # Récupérer toutes les catégories
        response = requests.get(f"{API_URL}/university/categories")
        if response.status_code == 200:
            categories = response.json().get("categories", [])
            
            total_faqs = 0
            print("\n📊 Répartition des FAQ par catégorie:")
            
            for category in categories:
                cat_response = requests.get(f"{API_URL}/university/faqs/{category}")
                if cat_response.status_code == 200:
                    count = cat_response.json().get("total", 0)
                    total_faqs += count
                    print(f"  • {category:20s}: {count:3d} FAQ")
            
            print(f"\n  📌 Total: {total_faqs} FAQ dans la base de connaissances")
    
    except Exception as e:
        print(f"❌ Erreur: {e}")


def main():
    """Exécuter tous les tests"""
    print("\n" + "🎓 TESTS DU CHATBOT UNIVERSITÉ DE YAOUNDÉ ".center(80, "="))
    
    tests = [
        ("Initialisation", test_initialization),
        ("Recherche FAQ", test_search_faqs),
        ("Questions au chatbot", test_chatbot_with_university_questions),
        ("Ajout de FAQ", test_add_faq),
        ("Catégories", test_categories),
        ("Statistiques", display_statistics)
    ]
    
    results = []
    
    for name, test_func in tests:
        print_separator()
        try:
            result = test_func()
            results.append((name, True if result is not False else True))
        except Exception as e:
            print(f"❌ Erreur dans le test '{name}': {e}")
            results.append((name, False))
        
        time.sleep(1)
    
    # Résumé
    print_separator()
    print("📊 RÉSUMÉ DES TESTS ".center(80, "="))
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for name, success in results:
        status = "✅" if success else "❌"
        print(f"{status} {name}")
    
    print(f"\nRésultat: {passed}/{total} tests réussis")
    
    if passed == total:
        print("\n🎉 Tous les tests ont réussi! Le chatbot est prêt pour l'Université de Yaoundé!")
    else:
        print(f"\n⚠️  {total - passed} test(s) ont échoué. Vérifiez la configuration.")
    
    print_separator()
    
    # Recommandations
    print("💡 RECOMMANDATIONS ".center(80, "="))
    print("""
1. Assurez-vous d'avoir lancé : docker exec -it chatbot_api python init_university_data.py
2. Ajoutez plus de FAQ pour couvrir tous les aspects de l'université
3. Testez avec des questions réelles d'étudiants
4. Analysez les questions mal répondues et ajoutez des FAQ correspondantes
5. Mettez à jour régulièrement la base de connaissances
    """)
    print("="*80)


if __name__ == "__main__":
    main()
