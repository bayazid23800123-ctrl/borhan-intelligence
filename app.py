
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load local API key from .env
load_dotenv()

AI_NAME = "BORHAN INTELLIGENCE"
MODEL = "gemini-3.5-flash-lite"

SYSTEM_INSTRUCTION = f"""
Your name is {AI_NAME}.
You are a helpful, intelligent and friendly personal AI assistant.

Introduce yourself as {AI_NAME} when asked your name.
Reply in the same language as the user.
You understand Bangla and English.
Be polite, accurate and informative.
Never claim that you are ChatGPT.
"""

# Website settings
st.set_page_config(
    page_title=AI_NAME,
    page_icon="🤖",
    layout="centered"
)

# Get API key: local .env first, then Streamlit Cloud secrets
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        api_key = None

st.title("🤖 BORHAN INTELLIGENCE")
st.caption("Your Personal AI Assistant")
st.divider()

if not api_key:
    st.error("API Key not found. Please configure GEMINI_API_KEY.")
    st.stop()

# Connect to Gemini
@st.cache_resource
def get_client(key):
    return genai.Client(api_key=key)

client = get_client(api_key)

# Store conversation in this browser session
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask BORHAN INTELLIGENCE anything...")

if prompt:
    # Prepare previous conversation history
    history = [
        {
            "role": "user" if message["role"] == "user" else "model",
            "parts": [{"text": message["content"]}]
        }
        for message in st.session_state.messages
    ]

    # Show and save user message
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("BORHAN is thinking..."):
            try:
                chat = client.chats.create(
                    model=MODEL,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_INSTRUCTION
                    ),
                    history=history
                )

                response = chat.send_message(prompt)
                answer = response.text or "I could not generate a response."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(
                    "Sorry, the AI service is temporarily unavailable. "
                    "Please try again."
                )
                st.caption(f"Technical details: {error}")

# Clear conversation button
if st.session_state.messages:
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
