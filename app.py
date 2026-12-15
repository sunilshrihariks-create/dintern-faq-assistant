import streamlit as st
from chatbot import get_response

st.set_page_config(
    page_title="Campus FAQ Assistant",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Campus FAQ Assistant")
st.caption("Your virtual assistant for common campus questions.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! Welcome to Campus FAQ Assistant. How can I help you today?"
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Ask your campus question..."):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    response = get_response(prompt)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    with st.chat_message("assistant"):
        st.write(response)

if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()
