#!/bin/bash

echo "🧪 TEST DU SCRAPING WEB"
echo "======================="
echo ""

# Test 1
echo "📝 Test 1: Question avec 'département'"
curl -s -X POST http://localhost:8023/chat \
  -H "Content-Type: application/json" \
  -d '{"content": "départements faculté sciences"}' | jq -r '.content' | head -c 200
echo "..."
echo ""

# Test 2
echo "📝 Test 2: Question avec 'doyen'"
curl -s -X POST http://localhost:8023/chat \
  -H "Content-Type: application/json" \
  -d '{"content": "qui est le doyen"}' | jq -r '.content' | head -c 200
echo "..."
echo ""

# Test 3
echo "📝 Test 3: Question avec 'inscription'"
curl -s -X POST http://localhost:8023/chat \
  -H "Content-Type: application/json" \
  -d '{"content": "comment s'\''inscrire"}' | jq -r '.content' | head -c 200
echo "..."
echo ""

echo "✅ Tests terminés"
echo ""
echo "💡 Pour voir les logs détaillés:"
echo "   docker-compose logs -f api | grep '🔍\\|🌐\\|📚\\|✅\\|⚠️'"
