content = '''import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

st.set_page_config(page_title="AI Multiverse Chat Studio", page_icon="rocket", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
}
h1, h2 {
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}
[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.05);
    border-radius: 14px;
    padding: 10px;
    border: 1px solid rgba(255,255,255,0.08);
}
section[data-testid="stSidebar"] {
    background: rgba(15, 12, 41, 0.9);
    border-right: 1px solid rgba(255,255,255,0.08);
}
.persona-box {
    background: rgba(167,139,250,0.12);
    border: 1px solid rgba(167,139,250,0.4);
    border-radius: 10px;
    padding: 12px;
    margin-top: 10px;
    color: #e0e0f0;
    font-size: 0.85rem;
}
.stChatInput textarea {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(167,139,250,0.3) !important;
}
</style>
""", unsafe_allow_html=True)

PERSONALITIES = {
    "Common Indian Man": {
        "prompt": "You are a typical common Indian man. Reply in Hinglish (Hindi-English mix), with everyday observations, occasional complaints about prices/traffic, and a relatable,
