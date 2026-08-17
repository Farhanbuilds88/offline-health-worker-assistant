import streamlit as st
from ollama import chat

st.set_page_config(
    page_title="Offline AI Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Offline AI Assistant")
st.caption("Powered by Qwen2.5-0.5B • Local Ollama")

# Store conversation in Streamlit session
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Ask a question...")

if prompt:
    # Show user's message
    st.chat_message("user").markdown(prompt)

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Get response from local Ollama
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chat(
                model="gb-health-test",
                messages=st.session_state.messages
            )

            answer = response["message"]["content"]

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })