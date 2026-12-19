def get_response(user_message):
   
    message = user_message.lower().strip()

    if message == "hello" or message == "hi":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I'm a simple Python chatbot."
    elif message == "help":
        return "Try saying: hello, how are you, what is your name, or bye."
    elif message == "thanks" or message == "thank you":
        return "You're welcome!"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that. Type 'help' to see what I can reply to."


def main():
    print("        Basic Chatbot      ")
    print("Type 'help' for ideas, or 'bye' to exit.\n")

    while True:
        user_message = input("You: ")

        if user_message.strip() == "":
            print("Bot: Please type something.")
            continue

        reply = get_response(user_message)
        print("Bot:", reply)

        if user_message.lower().strip() == "bye":
            break


if __name__ == "__main__":
    main()
