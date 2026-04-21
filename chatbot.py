print("AI Chatbot (type 'exit' to stop)")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        break

    if "hello" in user_input:
        print("Bot: Hi! How can I help you?")
    elif "ai" in user_input:
        print("Bot: AI stands for Artificial Intelligence. It enables machines to think and learn.")
    elif "python" in user_input:
        print("Bot: Python is a popular programming language used in AI and web development.")
    elif "name" in user_input:
        print("Bot: I am a simple AI chatbot created using Python.")
    else:
        print("Bot: Sorry, I don't understand that yet.") 