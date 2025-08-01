import datetime

def greet():
    print("Hello! I'm ChatBot. How can I help you today?")
    
def get_time():
    now = datetime.datetime.now()
    return now.strftime("Current time is %H:%M:%S")

def chatbot():
    greet()
    while True:
        user_input = input("You: ").lower()

        if "name" in user_input:
            print("Bot: I'm just a simple chatbot created by YOU!")
        elif "time" in user_input:
            print("Bot:", get_time())
        elif "help" in user_input:
            print("Bot: I can tell you the time, greet you, and chat a bit!")
        elif "bye" in user_input or "exit" in user_input:
            print("Bot: Goodbye! Have a great day!")
            break
        else:
            print("Bot: Sorry, I didn’t understand that.")

chatbot()
