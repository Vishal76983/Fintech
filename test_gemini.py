import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')

if not api_key:
    print("Error: GEMINI_API_KEY not found in .env")
else:
    print(f"DEBUG: Found API Key prefix: {api_key[:5]}")
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-flash-latest')
        response = model.generate_content("Say 'Hello, Gemini is working!'")
        print(f"AI Response: {response.text.strip()}")
    except Exception as e:
        print(f"Error communicating with Gemini: {e}")
