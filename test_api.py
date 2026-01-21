import sys
import asyncio
sys.path.insert(0, r"C:\Users\Logesh\Documents\New folder\llama-chatbot")

async def test_full_endpoint():
    try:
        from backend.app.main import app
        from backend.app.schemas import ChatRequest
        from fastapi.testclient import TestClient
        
        # Create test client
        client = TestClient(app)
        
        # Test health endpoint
        health_response = client.get("/health")
        print(f"Health endpoint: {health_response.status_code} - {health_response.json()}")
        
        # Test chat endpoint
        chat_response = client.post("/chat", json={"message": "Hello"})
        print(f"Chat endpoint: {chat_response.status_code}")
        print(f"Response: {chat_response.json()}")
        
        if chat_response.status_code == 200:
            print("\n✅ Full API working correctly!")
        else:
            print(f"\n❌ Chat endpoint returned {chat_response.status_code}")
            
    except Exception as e:
        print(f"❌ Error: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()

asyncio.run(test_full_endpoint())
