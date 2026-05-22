import requests
import streamlit as st

st.title("Multi Model Chat")

model = st.selectbox(
    "Model",
    [
        "openai/gpt-4.1-mini",
        "anthropic/claude-3-5-sonnet",
    ],
)

message = st.text_input("Message")

if st.button("Send") and message:
    res = requests.post(
        "http://127.0.0.1:8000/chat",
        json={"message": message, "model": model},
    )

    st.write(res.json()["response"])
