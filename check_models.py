import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def list_models():
    models = genai.list_models()
    for model in models:
        print(model)

if __name__ == "__main__":
    list_models()
    #check_models.py run krenge terminal per model list ajaegi phir koi chat supported model uthana hai or 
    #paste ker dena h main file m apni model = ker k

