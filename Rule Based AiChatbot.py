# ==========================================
# Project 1: Rule-Based AI Chatbot
# ==========================================

# Knowledge Base (Intent-Response Dictionary)

responses = {
    # Greetings
    "hello": "Hi there! How can I help you?",
    "hi": "Hello! Nice to meet you!",
    "hey": "Hey! How are you?",

    # Farewell
    "bye": "Goodbye! See you later!",
    "goodbye": "Goodbye! Have a great day!",

    # Help
    "help": "I can answer simple questions such as greetings, name, time, and basic chatting.",
    "what can you do": "I can chat with you and answer simple predefined questions.",

    # Name
    "what is your name": "I am a Rule-Based AI Chatbot!",
    "who are you": "I am a simple chatbot created using Python.",

    # Time
    "what time is it": "Sorry, I cannot show the real current time yet.",
    "current time": "Time feature is not implemented yet.",

    # Additional Intents (Extra Credit)
    "how are you": "I am doing great! Thanks for asking.",
    "thank you": "You are welcome!",
    "thanks": "Glad I could help!",
    "good morning": "Good morning! Have a wonderful day.",
    "good afternoon": "Good afternoon! Hope your day is going well.",
    "good night": "Good night! Sweet dreams.",
    "where are you from": "I live inside this Python program.",
    "who created you": "I was created by a programmer using Python.",
    "are you a robot": "Yes, I am a simple rule-based chatbot.",
    "tell me a joke": "Why did the programmer quit his job? Because he didn't get arrays!",
    "what is ai": "AI stands for Artificial Intelligence. It enables machines to mimic human intelligence.",
    "how old are you": "I do not have an age because I am a computer program."
}

print("=" * 50)
print("      WELCOME TO RULE-BASED AI CHATBOT")
print("=" * 50)
print("Type 'help' to see what I can do.")
print("Type 'exit' to quit the chatbot.\n")

# Continuous Chat Loop
while True:

    # User Input
    user_input = input("You: ")

    # Sanitization and Normalization
    clean_input = user_input.lower().strip()

    # Exit Condition
    if clean_input == "exit":
        print("Bot: Goodbye! Have a great day!")
        break

    # Intent Matching using Dictionary .get()
    response = responses.get(
        clean_input,
        "I do not understand. Please try something else or type 'help'."
    )

    # Display Response
    print("Bot:", response)

print("\nChatbot terminated successfully.")