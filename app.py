import streamlit as st
from agent import process_user_message

st.title("🔥 Jira Chatbot POC")

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("Enter command:")
if st.button("Send") and user_input:
    response = process_user_message(user_input, st.session_state.history)
    st.session_state.history.append({"user": user_input, "bot": response})

for chat in st.session_state.history[::-1]:
    st.markdown(f"**You:** {chat['user']}")
    st.markdown(f"**Bot:** {chat['bot']}")
