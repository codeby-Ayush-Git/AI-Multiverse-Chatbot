with open('app.py', 'r') as f:
    content = f.read()

old_imports = '''import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")'''

new_imports = '''import streamlit as st
from groq
