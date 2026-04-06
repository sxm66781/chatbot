# Django ChatterBot Terminal Client

## Description
- Terminal-based chatbot application
- Built using Python, Django, and ChatterBot
- Allows user to chat with a bot through the terminal

## Features
- Interactive terminal chat
- Uses ChatterBot for responses
- Trained with sample conversations
- Supports exit commands (quit, exit)

## Technologies Used
- Python
- Django
- ChatterBot
- SQLite

## Setup Instructions
- Create virtual environment
- Activate environment
- Install dependencies:
  pip install -r requirements.txt
- Run migrations:
  python manage.py migrate
- Run chatbot:
  python chat_client.py

## Example Interaction
- user: Hello
- bot: Hi there! How can I help you?
- user: What is your name?
- bot: I am DjangoBot, your terminal chat assistant.