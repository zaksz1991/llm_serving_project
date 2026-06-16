import streamlit as st
import requests

st.title("TinyLlama Chatbot")

# 1. Initialize chat history to persist messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# 2. Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 3. Accept user input using chat_input instead of text_input
if prompt := st.chat_input("What is up?"):
    # Display user message in chat message container
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 4. Call the backend with error handling
    try:
        response = requests.post("http://localhost:8000/chat", 
                                 json={"user_input": prompt, "system_prompt": "You are a helpful assistant."})
        response.raise_for_status() 
        reply = response.json()["reply"]
    except requests.exceptions.RequestException:
        reply = "Error: Could not connect to the backend server. Please ensure 'uvicorn main:app --reload' is running."

    # 5. Display assistant response and save to history
    with st.chat_message("assistant"):
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})