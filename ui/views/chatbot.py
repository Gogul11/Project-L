import streamlit as st
from api.chat_api import chat_api_call, get_chat_message, audio_api_call
from api.speech_api import speak
from streamlit_mic_recorder import mic_recorder
import base64
import asyncio

@st.dialog("Voice")
def voice():
    audio_input = mic_recorder(
        start_prompt="Start Recording",
        stop_prompt="Stop Recording",
        just_once=True,
        key="recorder",
        use_container_width=True
    )
    if audio_input:
        files = {
                "file" : (
                    "audio.wav",
                    audio_input["bytes"],
                    "audio/wav"
                )
            }

        with st.spinner("Thinking..."):
            res = asyncio.run(
                    audio_api_call(files, st.session_state.current_chat_id)
                )

        if not res:
            st.error("Audio API failed")
            return
        
        user_text = res.get("query", "")
        bot_text = res.get("message", "")

        st.session_state.messages.append({
            "role": "user",
            "content": user_text
        })

        with st.chat_message("user"):
            st.write(user_text)
        
        with st.chat_message("assistant"):
            with st.spinner("Processing..."):
                audio_bytes = asyncio.run( speak(bot_text))
            
                # st.audio(audio_bytes, format="audio/mp3")
                audio_base64 = base64.b64encode(audio_bytes).decode()

                st.markdown(
                    f"""
                    <audio autoplay>
                        <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
                    </audio>
                    """,
                    unsafe_allow_html=True,
                )

                st.write(bot_text)
        
        st.session_state.messages.append({
            "role": "assistant",
            "content": bot_text
        })

    if st.button("Close"):
        st.rerun()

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

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_input = st.chat_input("Ask a question")
    if st.button("Open Recorder"):
        voice()
    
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