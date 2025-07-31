from PyQt6.QtWidgets import QMainWindow, QTextEdit, QLineEdit, QPushButton, QApplication
from PyQt6.QtGui import QTextOption, QFont, QTextCursor
import sys
from backend import Chatbot
import threading


class ChatbotWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.chatbot = Chatbot()
        self.setMinimumSize(900, 600)  # Increased window size

        self.conversation_history = ""  # Initialize the conversation history

        # Add chat area widget
        self.chat_area = QTextEdit(self)
        self.chat_area.setGeometry(10, 10, 700, 450)  # Increased chat area size
        self.chat_area.setReadOnly(True)
        self.chat_area.setWordWrapMode(QTextOption.WrapMode.WordWrap)  # Enable word wrapping

        # Modern Style with background and text color adjustments
        self.chat_area.setStyleSheet("""
            background-color: #333333; 
            color: #FFFFFF; 
            font-size: 14px; 
            font-family: 'Segoe UI', sans-serif;
            padding: 10px;
            border-radius: 10px;
            line-height: 1.5;
            text-align: justify;
        """)
        self.chat_area.setFont(QFont("Segoe UI", 12))  # Modern font for readability

        # Add the input area widget
        self.input_field = QLineEdit(self)
        self.input_field.setGeometry(10, 470, 700, 40)  # Increased input field size
        self.input_field.setStyleSheet("""
            background-color: #444444;
            color: #FFFFFF;
            font-size: 14px;
            border: none;
            border-radius: 5px;
            padding: 10px;
        """)
        self.input_field.setPlaceholderText("Type your message...")  # Placeholder text
        self.input_field.returnPressed.connect(self.send_message)

        # Add the Send button
        self.button = QPushButton("Send", self)
        self.button.setGeometry(730, 470, 120, 40)
        self.button.setStyleSheet("""
            background-color: #4CAF50;
            color: white;
            font-size: 14px;
            border-radius: 5px;
            padding: 5px;
            border: none;
        """)
        self.button.clicked.connect(self.send_message)

        # Add the Clear Chat button
        self.clear_button = QPushButton("Clear", self)
        self.clear_button.setGeometry(730, 520, 120, 40)
        self.clear_button.setStyleSheet("""
            background-color: #F44336;
            color: white;
            font-size: 14px;
            border-radius: 5px;
            padding: 5px;
            border: none;
        """)
        self.clear_button.clicked.connect(self.clear_chat)

        # Set window properties
        self.setWindowTitle("Minimalistic Chatbot")
        self.setStyleSheet("background-color: #212121; border-radius: 10px;")
        self.show()

    def send_message(self):
        user_input = self.input_field.text().strip()
        if user_input:
            self.chat_area.append(
                f"<p style='color:#FFEB3B; font-weight:bold;'>Me:</p><p style='color:#FFFFFF;'>{user_input}</p>")
            self.input_field.clear()

            # Append user input to conversation history
            self.conversation_history += f"{user_input}\n"

            # Create and start a new thread to fetch the bot response with conversation history
            thread = threading.Thread(target=self.get_bot_response, args=(self.conversation_history,))
            thread.start()

    def get_bot_response(self, conversation_history):
        # Send the entire conversation history to the chatbot (without repeating "Bot:")
        response = self.chatbot.get_response(conversation_history)

        # Fix issue with newlines in bot's response and ensure proper formatting
        response_with_breaks = response.replace("\n", "<br>")  # Convert newlines to <br> for display

        # Update the UI with the bot's response in the main thread (now with "Bot:" label only once)
        self.chat_area.append(
            f"<p style='color:#4CAF50; font-weight:bold;'>Bot:</p><p style='color:#FFFFFF; background-color: #444444; padding: 10px; border-radius: 10px;'>{response_with_breaks}</p>")

        # Append bot's response to the conversation history (without repeating "Bot:")
        self.conversation_history += f"{response}\n"

        # Scroll to the bottom of the chat area automatically after new message
        cursor = self.chat_area.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)  # Corrected way to move to the end
        self.chat_area.setTextCursor(cursor)

    def clear_chat(self):
        self.chat_area.clear()
        self.conversation_history = ""  # Clear the conversation history as well


# main app
app = QApplication(sys.argv)
main_window = ChatbotWindow()
sys.exit(app.exec())
