# app.py
# --------------------------
# Advanced Streamlit Chatbot using Gemini API (google-genai client)
# --------------------------
# Install dependencies first:
#   pip install streamlit google-genai

import streamlit as st
from google import genai
from datetime import datetime

# --------------------------
# Streamlit Page Config
# --------------------------
st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖",
    layout="wide",
)

# --------------------------
# Sidebar
# --------------------------
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/2/2d/Google_Gemini_logo.svg", width=120)
    st.title("⚙️ Settings")

    # API Key
    api_key = st.text_input("🔑 Gemini API Key", type="password", value="")

    # Model Selection
    model = st.selectbox(
        "🤖 Select Model",
        ["gemini-2.5-flash", "gemini-1.5-pro"],
        index=0,
    )

    # Clear chat button
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []

# --------------------------
# Chat Session Initialization
# --------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------
# App Title
# --------------------------
st.markdown(
    "<h1 style='text-align: center; color: #4CAF50;'>🤖 Gemini AI Chatbot</h1>",
    unsafe_allow_html=True,
)

st.write("---")

# --------------------------
# Client Setup
# --------------------------
if api_key:
    client = genai.Client(api_key=api_key)

    # Chat UI
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.chat_message("user").markdown(f"👤 **You**: {msg['content']}")
        else:
            st.chat_message("assistant").markdown(f"🤖 **Gemini**: {msg['content']}")

    # User Input
    if prompt := st.chat_input("Type your message..."):
        # Store user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.chat_message("user").markdown(f"👤 **You**: {prompt}")

        try:
            # Generate AI response
            response = client.models.generate_content(
                model=model,
                contents=prompt,
            )

            ai_reply = response.text
            st.session_state.messages.append({"role": "assistant", "content": ai_reply})

            # Display AI message
            st.chat_message("assistant").markdown(f"🤖 **Gemini**: {ai_reply}")

        except Exception as e:
            st.error(f"⚠️ Error: {e}")
else:
    st.warning("⚠️ Please enter your Gemini API key in the sidebar to start chatting.")
