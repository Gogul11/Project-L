import streamlit as st
from api.chat_api import chat_api_call, get_chat_message
import time

async def chatbot():
    if "messages" not in st.session_state:
                st.session_state.messages = []

    if st.session_state.current_chat_id:
        with st.spinner("Fetching"):
            res = await get_chat_message(st.session_state.current_chat_id)
            
        if(res is None):
            st.error("Failed to fetch messages")
        else:
            st.session_state.messages = [
                {
                     "role" : msg[3],
                     "content" : msg[1]
                } for msg in res["message"]
            ]
            print(res["message"])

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
                if st.session_state.current_chat_id:
                    bot_reply = await chat_api_call(user_input, st.session_state.current_chat_id)
                else:
                     st.write("Something Went Wrong!")

            st.write(bot_reply["message"])

        st.session_state.messages.append({
            "role": "assistant",
            "content": bot_reply["message"]
        })