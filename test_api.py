#!/usr/bin/env python3
"""
Script de test pour l'API ChatBot
Usage: python test_api.py
"""

import requests
import json
import time

API_URL = "http://localhost:8023"


def print_separator():
    print("\n" + "="*60 + "\n")


def test_health():
    """Tester la santé de l'API"""
    print("🔍 Test 1: Vérification de la santé de l'API")
    try:
        response = requests.get(f"{API_URL}/health")
        print(f"Status: {response.status_code}")
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_root():
    """Tester la route racine"""
    print("🔍 Test 2: Route racine")
    try:
        response = requests.get(f"{API_URL}/")
        print(f"Status: {response.status_code}")
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_chat_simple():
    """Tester une question simple"""
    print("🔍 Test 3: Question simple au chatbot")
    try:
        message = {
            "content": "Bonjour! Comment vas-tu?"
        }
        print(f"Message envoyé: {message['content']}")
        
        response = requests.post(
            f"{API_URL}/chat",
            json=message,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status: {response.status_code}")
        result = response.json()
        print(f"\n📝 Réponse du bot:")
        print(f"ID: {result['id']}")
        print(f"Sender: {result['sender']}")
        print(f"Content: {result['content']}")
        print(f"Created at: {result['created_at']}")
        
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_chat_with_wikipedia():
    """Tester une question qui devrait utiliser Wikipedia"""
    print("🔍 Test 4: Question avec recherche Wikipedia")
    try:
        message = {
            "content": "Qui est Albert Einstein?"
        }
        print(f"Message envoyé: {message['content']}")
        print("⏳ Génération de la réponse (peut prendre 10-30 secondes)...")
        
        start_time = time.time()
        response = requests.post(
            f"{API_URL}/chat",
            json=message,
            headers={"Content-Type": "application/json"},
            timeout=60
        )
        elapsed_time = time.time() - start_time
        
        print(f"Status: {response.status_code}")
        print(f"Temps de réponse: {elapsed_time:.2f} secondes")
        
        result = response.json()
        print(f"\n📝 Réponse du bot:")
        print(f"Content: {result['content']}")
        
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def test_get_messages():
    """Tester la récupération de l'historique"""
    print("🔍 Test 5: Récupération de l'historique des messages")
    try:
        response = requests.get(f"{API_URL}/messages?limit=10")
        print(f"Status: {response.status_code}")
        
        result = response.json()
        print(f"\n📊 Statistiques:")
        print(f"Total de messages: {result['total']}")
        print(f"Messages récupérés: {len(result['messages'])}")
        
        if result['messages']:
            print(f"\n📝 Dernier message:")
            last_msg = result['messages'][0]
            print(f"ID: {last_msg['id']}")
            print(f"Sender: {last_msg['sender']}")
            print(f"Content: {last_msg['content'][:100]}...")
        
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


def main():
    """Exécuter tous les tests"""
    print("\n" + "🚀 DÉBUT DES TESTS DE L'API CHATBOT ".center(60, "="))
    
    tests = [
        ("Santé de l'API", test_health),
        ("Route racine", test_root),
        ("Question simple", test_chat_simple),
        ("Question Wikipedia", test_chat_with_wikipedia),
        ("Historique", test_get_messages)
    ]
    
    results = []
    
    for name, test_func in tests:
        print_separator()
        success = test_func()
        results.append((name, success))
        
        if success:
            print(f"\n✅ Test '{name}' réussi!")
        else:
            print(f"\n❌ Test '{name}' échoué!")
        
        time.sleep(1)  # Pause entre les tests
    
    # Résumé
    print_separator()
    print("📊 RÉSUMÉ DES TESTS ".center(60, "="))
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for name, success in results:
        status = "✅" if success else "❌"
        print(f"{status} {name}")
    
    print(f"\nRésultat: {passed}/{total} tests réussis")
    
    if passed == total:
        print("\n🎉 Tous les tests ont réussi!")
    else:
        print(f"\n⚠️  {total - passed} test(s) ont échoué")
    
    print_separator()


if __name__ == "__main__":
    main()
