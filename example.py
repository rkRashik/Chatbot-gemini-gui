import google.generativeai as genai
import os


class Chatbot:
    def __init__(self):
        # Get the Gemini API key from environment variables
        key = os.getenv("GEMINI_API_KEY")
        if not key:
            raise ValueError(
                "GEMINI_API_KEY environment variable is not set."
            )
        genai.configure(api_key=key)
        self.model = genai.GenerativeModel("gemini-1.5-flash-latest")



    def get_response(self, user_input):
        # Sends user input to the Gemini API and returns the text response.
        try:
            response = self.model.generate_content(user_input)
            return response.text

        except Exception as e:
            return f"An error occurred: {e}"

if __name__ == "__main__":
    chatbot = Chatbot()
    response = chatbot.get_response("Write a joke about Bangladesh Cricket")
    print(response)
