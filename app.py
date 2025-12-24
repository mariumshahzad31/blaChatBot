import streamlit as st
from chatbot import get_response, history

st.set_page_config(
    page_title="Beacon Light Academy Chatbot",
    page_icon="🎓",
    layout="centered"
)

st.markdown(
    """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🎓 Beacon Light Academy Chatbot")
st.caption("Ask anything about Beacon Light Academy")

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

prompt = st.chat_input("Ask a question...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    reply = get_response(prompt)

    with st.chat_message("assistant"):
        st.markdown(reply)

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

st.sidebar.title("Options")

if st.sidebar.button("Clear Chat History"):
    st.session_state.messages.clear()
    history.clear()
    st.sidebar.success("Chat cleared")

st.sidebar.markdown("---")
st.sidebar.markdown("Beacon Light Academy Chatbot")
st.sidebar.markdown("Edexcel O & A Levels")
st.sidebar.markdown("Karachi Campuses")
st.sidebar.markdown("Built using Python & Streamlit")
