import streamlit as st
from dotenv import load_dotenv
from memory_chat import get_response, get_history, clear_history

load_dotenv()

st.set_page_config(page_title="Chatbot with Memory", page_icon="🧠", layout="wide")
st.title("🧠 Chatbot with Memory")
st.caption("Remembers your conversation using Redis — even across sessions!")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    session_id = st.text_input("Session ID", value="user_pramod", help="Change this to start a new memory session")
    memory_window = st.slider("Memory window (messages)", 4, 20, 10, help="How many past messages to remember")

    if st.button("🗑️ Clear Memory", use_container_width=True):
        clear_history(session_id)
        st.success("Memory cleared!")
        st.rerun()

    st.markdown("---")
    st.markdown("**How it works:**")
    st.markdown("- Each session ID has its own memory")
    st.markdown("- Redis stores conversation history")
    st.markdown("- GPT-4 sees past messages for context")
    st.markdown("- Memory persists even if you close the browser")

# Load history from Redis
history = get_history(session_id, memory_window)

# Display chat history
for msg in history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input
if prompt := st.chat_input("Type your message..."):
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = get_response(prompt, session_id, memory_window)
        st.markdown(response)
