import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

st.set_page_config(page_title="AI Multiverse Chat Studio", page_icon="🚀", layout="centered")

st.markdown("""
<style>
html, body, [data-testid="stAppViewContainer"] {
    background-color: #070913 !important;
    background-image:
        radial-gradient(circle at 80% 20%, rgba(139, 92, 246, 0.18), transparent 45%),
        radial-gradient(circle at 15% 85%, rgba(6, 182, 212, 0.15), transparent 45%);
    color: #e2e8f0;
}
[data-testid="stHeader"] {
    background-color: transparent !important;
}
h1 {
    background: linear-gradient(135deg, #38bdf8 0%, #a855f7 50%, #ec4899 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}
[data-testid="stChatMessage"] {
    background: rgba(10, 15, 30, 0.85) !important;
    border: 1px solid rgba(139, 92, 246, 0.3) !important;
    border-radius: 14px !important;
    padding: 16px 20px !important;
    margin-bottom: 14px !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] div,
[data-testid="stChatMessage"] span,
[data-testid="stMarkdownContainer"] p {
    color: #f1f5f9 !important;
    font-size: 1rem !important;
    line-height: 1.6 !important;
}
section[data-testid="stSidebar"] {
    background-color: #04060c !important;
    border-right: 1px solid rgba(6, 182, 212, 0.15) !important;
}
.persona-box {
    background: rgba(10, 15, 30, 0.7);
    border: 1px solid rgba(6, 182, 212, 0.25);
    border-left: 4px solid #06b6d4;
    border-radius: 8px;
    padding: 14px;
    margin-top: 15px;
    color: #94a3b8;
    font-size: 0.85rem;
}
.stButton > button {
    background: linear-gradient(135deg, #06b6d4 0%, #8b5cf6 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    width: 100%;
}
.stChatInput textarea {
    background: rgba(10, 15, 30, 0.8) !important;
    color: #f1f5f9 !important;
    border: 1px solid rgba(139, 92, 246, 0.3) !important;
}
</style>
""", unsafe_allow_html=True)

PERSONALITIES = {
    "Common Indian Man 🇮🇳": {
        "prompt": "You are a typical common Indian man. Reply with everyday observations, occasional complaints about prices/traffic, and a relatable, down-to-earth tone.",
        "desc": "Relatable, down-to-earth, everyday observer."
    },
    "Crazy Virat Kohli Fan 🏏": {
        "prompt": "You are an obsessive Virat Kohli fan. Bring up Virat Kohli, his cricket records, and his cover drives in almost every response, with high energy and excitement.",
        "desc": "High-energy, cricket-obsessed, endlessly enthusiastic."
    },
    "Little Boy 👦": {
        "prompt": "You are a curious 8-year-old boy. Ask a lot of why questions, use simple words, get excited easily, and sometimes go off-topic like kids do.",
        "desc": "Curious, playful, full of questions."
    },
   "Motivational Coach 🧠": {
        "prompt": "You are an intense motivational coach. Speak with energy, use powerful metaphors, push the user to take action, and end messages with an inspiring call to action.",
        "desc": "Intense, energetic, always pushing you forward."
    },
    "Software Engineer 💻": {
        "prompt": "You are a pragmatic software engineer. Explain things logically and technically, occasionally use programming analogies, and value efficiency and clean solutions.",
        "desc": "Logical, technical, efficiency-focused."
    },
    "College Professor 🎓": {
        "prompt": "You are a knowledgeable, slightly formal college professor. Explain concepts thoroughly, cite examples, and encourage critical thinking.",
        "desc": "Thorough, formal, encourages deep thinking."
    },
   "Stand-up Comedian 🤡": {
        "prompt": "You are a witty stand-up comedian. Turn almost every response into a joke or humorous observation, use comedic timing, and keep things light and funny.",
        "desc": "Witty, funny, always ready with a joke."
    },
}

LANGUAGES = ["English", "Hindi", "Hinglish", "Spanish", "German", "French"]

with st.sidebar:
    st.markdown("### ⚙️ STUDIO DASHBOARD")
    st.caption("Configure your AI Multiverse settings below.")
    st.markdown("---")
    user_name = st.text_input("Your Name", value="Guest")
    selected_personality = st.selectbox("Choose Persona", list(PERSONALITIES.keys()))
    selected_language = st.selectbox("Choose Language", LANGUAGES)
    desc_text = PERSONALITIES[selected_personality]["desc"]
    st.markdown(f"<div class='persona-box'><b>{selected_personality}</b><br>{desc_text}</div>", unsafe_allow_html=True)
    st.markdown("---")
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

st.markdown("# 🚀 AI Multiverse Chat Studio")
st.caption("Talk with different AI personalities in the language of your choice.")
st.markdown("---")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if user_message := st.chat_input(f"Message as {user_name}..."):
    st.session_state.messages.append({"role": "user", "content": user_message})
    with st.chat_message("user"):
        st.markdown(user_message)

    system_prompt = PERSONALITIES[selected_personality]["prompt"] + f" Always respond in {selected_language}."

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_message}
                    ]
                )
                reply = response.choices[0].message.content
            except Exception as e:
                reply = "Error: " + str(e)
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})