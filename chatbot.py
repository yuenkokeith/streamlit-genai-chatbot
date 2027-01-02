from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq


# load the env variables
load_dotenv()

# streamlit page setup
st.set_page_config(
    page_title="💬 Generative AI Chatbot",
    page_icon="",
    layout="centered",
)

st.title("⚞^◕⩊◕^⚟ Generative AI Chatbot")
st.write("Hello! This is Sin Yuen Ko my GenAI Chatbot")
st.write("Technology Stack: LLM / Groq / OpenAI / model: gpt-oss-120b / Python")
#st.markdown("You can use **bold**, *italics*, and [links](https://streamlit.io).")
#st.text("This is fixed-width plain text.")
#st.caption("This is a small caption.")

# initiate chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# show chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# llm initiate
llm = ChatGroq(
     model="openai/gpt-oss-120b",
     temperature=0.0,
)

st.link_button("🚀 Or visit my other RAG-powered GenAI APP", "https://sinyuenko-genai-rag-document.streamlit.app/")
st.link_button("🚀 Or visit my other GenAI with CrewAI - Multi-Agents System", "https://sinyuenko-genai-multi-ai-agents-system.streamlit.app/")

# input box
st.write("After the upload is completed, the content will be stored to a vectorDB for LLM to access and use it to answer your question")
st.divider()
user_prompt = st.chat_input("Please type your question to ask AI Chatbot for help")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    response = llm.invoke(
        input= [{"role": "system", "content":"You are a helpful assistant"}, *st.session_state.chat_history]

    )

    assistant_response = response.content
    st.session_state.chat_history.append({"role": "assistant", "content":assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)


# st.divider(gap="small", width="stretch")
# url = "https://sinyuenko-genai-rag-document.streamlit.app/"
# st.markdown(f"visit my other [RAG-powered GenAI APP]({url}) for details.")
