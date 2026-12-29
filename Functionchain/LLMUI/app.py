import os
import streamlit as st
from dotenv import load_dotenv, find_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

_ = load_dotenv(find_dotenv())

st.set_page_config(page_title="Gemini Chat", page_icon="✨")
st.title("✨ Gemini Chat")


@st.cache_resource
def get_chain():
    model = os.environ.get("GEMINI_API_MODEL", "gemini-2.5-flash")
    api_key = os.environ.get("GEMINIAI_API_KEY")

    client = ChatOpenAI(
        model=model,
        api_key=api_key,
        max_tokens=500,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )
    prompt = ChatPromptTemplate.from_template("{question}")
    return prompt | client | StrOutputParser()


chain = get_chain()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render existing messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input box
if user_input := st.chat_input("Ask Gemini anything..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        reply = st.write_stream(chain.stream({"question": user_input}))

    st.session_state.messages.append({"role": "assistant", "content": reply})