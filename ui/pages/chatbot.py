import streamlit as st
from api.chat_api import chat_api_call
import time

async def chatbot():

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_input = st.chat_input("Ask a question")

    # audio_input = st.audio_input()

    if user_input:
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                bot_reply = await chat_api_call(user_input)

            st.write(bot_reply["message"])

        st.session_state.messages.append({
            "role": "assistant",
            "content": bot_reply["message"]
        })