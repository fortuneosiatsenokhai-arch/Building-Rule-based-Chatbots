print("Welcome to the school Library Bot!")
print("Ask me about hours, boks, or library cards. Type 'bye' ro exit.\n")

available_books = ["hary potter", "percy jaxon", "diary of a wimpy kid", "wonder"]
while True:
    user_input = input("You: ").lower()
    if "bye" in user_input or "exit" in user_input:
        print("Bot: Goodbye! Happy reading!")
        break
    elif "hello" in user_input or "hi" in user_input:
        print("Bot: Hello! How can i help you in the library today")

    elif "hours" in user_input or "open" in user_input:
        print("Bot: The library is open Monday to Friday, from 8:00 AM to 4:00 PM.")

    elif "borrow" in user_input or "Days" in user_input:
        print("Bot: You can borrow up to 3 books for 14 days.")

    else:
        print("Bot: Sorry, I didn't understand that. Try asking about 'hours'," \
        "'borrow, or a 'book'.") 