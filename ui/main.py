import streamlit as st

from pages.chatbot import chatbot 

st.set_page_config(page_title='Project L', layout="wide")


def home():
    st.title("Project L")
    st.write("Welcome to Project L")


pages = [
        st.Page(home, title="L"),
        st.Page(chatbot, title="Chatbot")
]

pg = st.navigation(pages)
pg.run()