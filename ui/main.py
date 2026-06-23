import streamlit as st
import asyncio
from datetime import date
from streamlit_mic_recorder import mic_recorder

from views.chatbot import chatbot 
from api.chat_api import get_all_chat, create_new_chat
from logger import write_log
from styles import style

st.set_page_config(page_title='Project L', layout="wide")
write_log(0, f"Frontend Logs : {date.today()}")

st.markdown(f"""
{style}
""", unsafe_allow_html=True)
if "page" not in st.session_state:
    st.session_state.page = "Home"

with st.sidebar:
    if st.button("Start L"):
        new_chat = asyncio.run(create_new_chat())
        if(new_chat["success"]):
            st.session_state.current_chat_id = new_chat["chat_id"]
            st.session_state.page = "chatbot"
            st.rerun()

    st.divider()

    chat_history = asyncio.run(get_all_chat())

    for chat in chat_history:
        if st.button(chat[1], key=chat[0], use_container_width=True):
            st.session_state.current_chat_id = chat[0]
            st.session_state.page = "chatbot"
            st.rerun()


if st.session_state.page == "chatbot":
    asyncio.run(chatbot())
else:
    st.write("Home Page")

    audio = mic_recorder(
        start_prompt="🎤 Start Recording",
        stop_prompt="⏹️ Stop Recording",
        key="recorder"
    )

    if audio:
        st.audio(audio["bytes"])