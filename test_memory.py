import sys
sys.path.insert(0, r"C:\Users\Logesh\Documents\New folder\llama-chatbot")

# Test imports
try:
    from backend.app.memory import add_message, get_history, get_history_messages
    from backend.app.schemas import ChatMessage
    
    # Test functionality
    add_message("user", "Hello")
    add_message("assistant", "Hi there!")
    
    print("History as dicts:", get_history())
    print("History as messages:", get_history_messages())
    print("\n✅ All imports and functions working correctly!")
    
except Exception as e:
    print(f"❌ Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
