from pathlib import Path
import os
import streamlit as st # frontend
from dotenv import load_dotenv # retrive Important data
from groq import Groq

# Load env
load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")

api_key = os.getenv("GROQ_API_KEY")
if api_key:
    client = Groq(api_key=api_key)
else:
    client = None
    st.warning("GROQ_API_KEY was not found. Add it to the .env file and restart the app.")

# Page Configuration
st.set_page_config(page_title="AI ChatBot",page_icon="🧊",layout="centered")

# Title
st.title("AI ChatBot")
st.write("Chat with Gemini")

# session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]): # {role : ai,assistant,human,user}
        st.markdown(message["content"])  # {"content": "Your question or ai response"}

# user input
user_input = st.chat_input("Type your message...")

if user_input:

    # display user input
    st.chat_message("user").markdown(user_input)

    # save user input
    st.session_state.messages.append({
        "role":"user",
        "content":user_input
    })

    if client is None:
        ai_response = "The GROQ_API_KEY is missing. Please add it to your .env file and restart the app."
        st.error(ai_response)
    else:
        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": user_input}],
                temperature=0.7,
            )
            ai_response = response.choices[0].message.content
        except Exception as e:
            ai_response = f"Sorry, I couldn't generate a response right now. Error: {e}"
            st.error(ai_response)

    # display AI response
    st.chat_message("assistant").markdown(ai_response)

    # save AI reponse
    st.session_state.messages.append({
        "role":"assistant",
        "content":ai_response
    })