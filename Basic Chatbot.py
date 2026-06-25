def basic_chatbot():
    print("Chatbot: Hello! Type something to start chatting (type 'bye' to exit).")
    while True:
        user = input("You: ").lower().strip()
        if user=="hello":
            print("Chatbot: Hi")
        elif user=="how are you":
            print("Chatbot: I'm fine, thanks!")
        elif user=="bye":
            print("Chatbot: Goodbye!")
            break
        else:
            print("I didn't understand your language.")
basic_chatbot()