import streamlit as st
from langchain_classic.memory import ConversationBufferWindowMemory

def init_session():

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    if "memory" not in st.session_state:
        st.session_state.memory = ConversationBufferWindowMemory(
            k=3,
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )