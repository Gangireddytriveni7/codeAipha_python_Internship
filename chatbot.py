print("🤖 Welcome to Basic Chatbot!")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hi! Nice to meet you 😊")

    elif "how are you" in user:
        print("Bot: I'm fine, thank you! How are you?")

    elif "your name" in user:
        print("Bot: My name is PythonBot.")

    elif "thank" in user:
        print("Bot: You're welcome! 😊")

    elif user == "bye":
        print("Bot: Goodbye! Have a great day! 👋")
        break

    else:
        print("Bot: Sorry, I don't understand that.")