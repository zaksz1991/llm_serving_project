import streamlit as st
import requests

st.title("TinyLlama Chatbot")
system_prompt = st.text_input("Bot Persona:", "You are a helpful assistant.")
user_input = st.text_input("Your message:")

if st.button("Send"):
    response = requests.post("http://localhost:8000/chat", 
                             json={"user_input": user_input, "system_prompt": system_prompt})
    st.write(response.json()["reply"])