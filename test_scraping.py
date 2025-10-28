#!/usr/bin/env python3
"""
Script de test pour le scraping des sites officiels de l'Université de Yaoundé
Usage: python test_scraping.py
"""

import sys
sys.path.append('/app')

from app.university_scraper import (
    search_on_university_website,
    smart_university_search,
    get_admission_info,
    get_programs_info,
    get_contact_info
)


def print_separator():
    print("\n" + "="*80 + "\n")


def test_site_accessibility():
    """Tester l'accessibilité des sites officiels"""
    print("🔍 Test 1: Accessibilité des sites officiels")
    
    sites = [
        "https://uy1.cm",
        "https://uy1.uninet.cm",
        "http://www.uy1.uninet.cm"
    ]
    
    # Headers pour simuler un navigateur
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'fr-FR,fr;q=0.9',
        'Connection': 'keep-alive'
    }
    
    import requests
    
    for site in sites:
        try:
            print(f"\n  Tentative d'accès à {site}...")
            response = requests.get(site, timeout=10, verify=False, headers=headers, allow_redirects=True)
            
            if response.status_code == 200:
                print(f"  ✅ {site} est accessible (Code: {response.status_code})")
                print(f"     Taille: {len(response.content)} octets")
                
                # Essayer d'extraire du contenu
                from bs4 import BeautifulSoup
                soup = BeautifulSoup(response.content, 'html.parser')
                title = soup.find('title')
                if title:
                    print(f"     Titre: {title.get_text(strip=True)[:50]}")
            else:
                print(f"  ⚠️  {site} répond avec le code {response.status_code}")
        
        except requests.exceptions.Timeout:
            print(f"  ⏱️  Timeout pour {site}")
        except requests.exceptions.ConnectionError:
            print(f"  ❌ Impossible de se connecter à {site}")
        except Exception as e:
            print(f"  ❌ Erreur pour {site}: {str(e)[:50]}")


def test_general_search():
    """Tester la recherche générale sur les sites"""
    print("🔍 Test 2: Recherche générale sur les sites")
    
    test_queries = [
        "inscription",
        "admission",
        "programmes",
        "contact"
    ]
    
    for query in test_queries:
        print(f"\n  Recherche: '{query}'")
        try:
            results = search_on_university_website(query, max_results=2)
            
            if results:
                print(f"  ✅ {len(results)} résultat(s) trouvé(s)")
                for result in results:
                    print(f"     Source: {result['source']}")
                    print(f"     Contenu: {result['content'][:100]}...")
            else:
                print(f"  ⚠️  Aucun résultat trouvé")
        
        except Exception as e:
            print(f"  ❌ Erreur: {str(e)[:50]}")


def test_smart_search():
    """Tester la recherche intelligente"""
    print("🔍 Test 3: Recherche intelligente (smart_university_search)")
    
    test_questions = [
        "Comment s'inscrire à l'université ?",
        "Quelles formations sont disponibles ?",
        "Comment contacter l'administration ?",
        "Où se trouve le campus ?"
    ]
    
    for question in test_questions:
        print(f"\n  Question: '{question}'")
        try:
            result = smart_university_search(question)
            
            if result:
                print(f"  ✅ Réponse trouvée ({len(result)} caractères)")
                print(f"     Aperçu: {result[:150]}...")
            else:
                print(f"  ⚠️  Aucune réponse trouvée")
        
        except Exception as e:
            print(f"  ❌ Erreur: {str(e)[:50]}")


def test_specific_pages():
    """Tester l'accès aux pages spécifiques"""
    print("🔍 Test 4: Accès aux pages spécifiques")
    
    tests = [
        ("Admission", get_admission_info),
        ("Programmes", get_programs_info),
        ("Contact", get_contact_info)
    ]
    
    for name, func in tests:
        print(f"\n  Test page '{name}'...")
        try:
            content = func()
            
            if content:
                print(f"  ✅ Contenu trouvé ({len(content)} caractères)")
                print(f"     Aperçu: {content[:150]}...")
            else:
                print(f"  ⚠️  Aucun contenu trouvé")
        
        except Exception as e:
            print(f"  ❌ Erreur: {str(e)[:50]}")


def test_full_workflow():
    """Tester le workflow complet comme dans l'API"""
    print("🔍 Test 5: Workflow complet (simulation API)")
    
    test_questions = [
        "Quelles sont les conditions d'admission à l'UY1 ?",
        "Combien coûtent les frais de scolarité ?",
        "Y a-t-il un Master en informatique ?"
    ]
    
    for question in test_questions[:2]:  # Limiter à 2 pour ne pas surcharger
        print(f"\n  Question: '{question}'")
        print(f"  {'─'*70}")
        
        try:
            # Simuler le workflow de l'API
            print(f"  1️⃣  Recherche sur les sites officiels...")
            result = smart_university_search(question)
            
            if result:
                print(f"  ✅ Trouvé sur les sites officiels")
                print(f"  📄 Contenu ({len(result)} caractères):")
                print(f"     {result[:300]}...")
                print(f"  \n  2️⃣  Ce contenu serait envoyé à Llama 3.2 pour génération")
            else:
                print(f"  ⚠️  Rien trouvé sur les sites")
                print(f"  2️⃣  Fallback sur la base FAQ locale...")
                print(f"  3️⃣  Puis génération avec Llama 3.2")
        
        except Exception as e:
            print(f"  ❌ Erreur: {str(e)}")


def display_recommendations():
    """Afficher des recommandations"""
    print("💡 RECOMMANDATIONS ".center(80, "="))
    print("""
✅ SI LES SITES SONT ACCESSIBLES :
   - Le chatbot pourra extraire les infos en temps réel
   - Les réponses seront toujours à jour
   - Pas besoin de maintenance de la base FAQ

⚠️  SI LES SITES NE SONT PAS ACCESSIBLES :
   - Le chatbot utilisera la base FAQ locale
   - Assurez-vous que la base FAQ est bien remplie
   - Lancez: docker exec -it chatbot_api python init_university_data.py

🔧 AMÉLIORER LA PERFORMANCE :
   - Implémenter un cache pour les résultats fréquents
   - Combiner scraping + base FAQ pour plus de fiabilité
   - Monitorer les logs pour identifier les problèmes

📊 MONITORING :
   - Vérifier régulièrement que les sites sont accessibles
   - Analyser les logs : docker-compose logs -f api | grep "🌐"
   - Tester manuellement : python test_scraping.py
    """)
    print("="*80)


def main():
    """Exécuter tous les tests"""
    print("\n" + "🌐 TESTS DU SCRAPING DES SITES OFFICIELS ".center(80, "="))
    
    import urllib3
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    
    tests = [
        ("Accessibilité des sites", test_site_accessibility),
        ("Recherche générale", test_general_search),
        ("Recherche intelligente", test_smart_search),
        ("Pages spécifiques", test_specific_pages),
        ("Workflow complet", test_full_workflow)
    ]
    
    for name, test_func in tests:
        print_separator()
        try:
            test_func()
        except Exception as e:
            print(f"❌ Erreur dans le test '{name}': {e}")
        
        import time
        time.sleep(1)
    
    print_separator()
    display_recommendations()


if __name__ == "__main__":
    main()
