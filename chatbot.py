import os
import google.generativeai as genai
from dotenv import load_dotenv

# ✅ Load environment variables from .env
load_dotenv()

# ✅ Use GEMINI API key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


# Initialize Gemini model
model = genai.GenerativeModel('gemini-2.0-flash-thinking-exp-01-21')


# FAQ prompt
faq_prompt = """
You are a helpful FAQ bot. Answer only predefined questions listed below.
If asked anything else, say: "Sorry, I can only answer specific questions."

FAQs:
1. Who are you? => "I'm a Ghost"
2. What can you do? => "I can do anything you want me to do"
3. Bring me a glass of lassi? => "OK, here is your glass of lassi."
4. Where is the lassi bro? => "Sorry, I can only answer specific questions."
5. OK ghost good bye => "Good bye sweetie"
 
"""

# Function to ask question to Gemini
def ask_ghost_faq(question):
    convo = model.start_chat()
    convo.send_message(faq_prompt)
    response = convo.send_message(question)
    return response.text.strip()

# Chat loop
if __name__ == "__main__":
    print("👻 Welcome to the Ghost FAQ BOT (Gemini)!")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("GhostBot: Good bye sweetie 👻")
            break
        answer = ask_ghost_faq(user_input)
        print("GhostBot:", answer)
