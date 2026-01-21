import sys
import asyncio
sys.path.insert(0, r"C:\Users\Logesh\Documents\New folder\llama-chatbot")

async def test_llm():
    try:
        from backend.app.llm import query_llama
        from backend.app.memory import add_message
        
        # Test LLM query (will fail gracefully if Ollama not running)
        result = await query_llama("Hello, this is a test")
        print(f"LLM Response: {result}")
        
        # Test that it returns an error message instead of crashing
        if "Could not connect" in result or "LLM error" in result:
            print("\n✅ Error handling working correctly - Ollama not running but API didn't crash!")
        else:
            print("\n✅ Ollama is running and responded successfully!")
            
    except Exception as e:
        print(f"❌ Error: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()

asyncio.run(test_llm())
