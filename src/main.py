from engine import AIAssistant

def start_app():
    bot = AIAssistant()
    if bot.load_data():
        print("✅ System Ready! Ask about CS230.")
        while True:
            query = input("\nYou: ")
            if query.lower() in ['exit', 'quit']: break
            print("AI is thinking...")
            print(f"AI: {bot.get_response(query)}")

if __name__ == "__main__":
    start_app()