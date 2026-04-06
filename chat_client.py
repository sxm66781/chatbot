import os
import sys
import logging
import django

# Suppress unnecessary logs for a cleaner terminal
logging.disable(logging.CRITICAL)

# Set up Django environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "chatbot_project.settings")
django.setup()

from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer


def create_bot():
    """
    Create and train the ChatterBot instance.
    """
    bot = ChatBot(
        "DjangoBot",
        storage_adapter="chatterbot.storage.SQLStorageAdapter",
        logic_adapters=[
            "chatterbot.logic.BestMatch",
            "chatterbot.logic.TimeLogicAdapter",
            "chatterbot.logic.MathematicalEvaluation",
        ],
        database_uri="sqlite:///db.sqlite3",
    )

    trainer = ListTrainer(bot)

    # Train the bot with sample conversations
    trainer.train([
        "Good morning!",
        "I am doing very well, thank you for asking.",
        "How are you doing?",
        "I am doing very well, thank you for asking.",
        "You're welcome.",
        "Do you like hats?",
        "Hello",
        "Hi there! How can I help you?",
        "What is your name?",
        "I am DjangoBot, your terminal chat assistant.",
        "Bye",
        "Goodbye! Have a great day.",
        "How are you?",
        "I am doing very well, thank you for asking.",
        "Thank you",
        "You are welcome.",
        "What can you do?",
        "I can chat with you in the terminal.",
    ])

    return bot


def run():
    """
    Start the terminal chat session.
    """
    print("\n=== DjangoBot Terminal Client ===")
    print("Type 'quit' or 'exit' to end the session.\n")

    print("Loading bot, please wait...")
    bot = create_bot()
    print("Bot is ready. Start chatting.\n")

    while True:
        try:
            user_input = input("user: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ("quit", "exit"):
                print("bot: Goodbye!\n")
                sys.exit(0)

            response = bot.get_response(user_input)
            print(f"bot: {response}\n")

        except KeyboardInterrupt:
            print("\nbot: Session ended. Goodbye!\n")
            sys.exit(0)

        except Exception as e:
            print(f"bot: An error occurred: {e}\n")
            sys.exit(1)


if __name__ == "__main__":
    run()