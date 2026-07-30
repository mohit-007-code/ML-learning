import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="Chat Bot", page_icon="🤖")

st.title("🤖 Chat Bot")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# ChatGPT type input
question = st.chat_input("Ask any question...")

if question:
    # Add user message to history
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Show user message
    with st.chat_message("user"):
        st.write(question)

    # Show assistant response with streaming
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            stream = client.chat.completions.create(
                model="qwen/qwen3-32b",
                messages=st.session_state.messages,
                stream=True
            )

        answer = st.write_stream(
            chunk.choices[0].delta.content or ""
            for chunk in stream
        )

    # Add assistant response to history
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })