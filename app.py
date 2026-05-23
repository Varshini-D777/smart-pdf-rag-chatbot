import os
from dotenv import load_dotenv

import time
import streamlit as st

from openai import OpenAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# PAGE CONFIG
st.set_page_config(
    page_title="Smart PDF RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

# CUSTOM CSS
st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(to right, #141e30, #243b55);
        color: white;
    }

    .main-title {
        text-align: center;
        font-size: 50px;
        font-weight: bold;
        color: #ffffff;
        margin-top: 10px;
        animation: fadeIn 2s;
    }

    .sub-title {
        text-align: center;
        font-size: 20px;
        color: #dcdcdc;
        margin-bottom: 30px;
        animation: fadeIn 3s;
    }

    .chat-box {
        background-color: rgba(255,255,255,0.08);
        padding: 20px;
        border-radius: 20px;
        margin-top: 20px;
        box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
        animation: slideUp 0.8s ease-in-out;
    }

    .answer-box {
        background-color: rgba(0,0,0,0.25);
        padding: 20px;
        border-radius: 15px;
        margin-top: 15px;
        font-size: 18px;
        line-height: 1.7;
    }

    .stTextInput > div > div > input {
        border-radius: 15px;
        padding: 15px;
        font-size: 18px;
    }

    .stButton button {
        width: 100%;
        border-radius: 15px;
        height: 50px;
        font-size: 18px;
        font-weight: bold;
        background: linear-gradient(to right, #00c6ff, #0072ff);
        color: white;
        border: none;
        transition: 0.3s;
    }

    .stButton button:hover {
        transform: scale(1.03);
        background: linear-gradient(to right, #ff512f, #dd2476);
    }

    @keyframes fadeIn {
        from {
            opacity: 0;
        }
        to {
            opacity: 1;
        }
    }

    @keyframes slideUp {
        from {
            transform: translateY(40px);
            opacity: 0;
        }
        to {
            transform: translateY(0px);
            opacity: 1;
        }
    }

    </style>
    """,
    unsafe_allow_html=True
)

# TITLE
st.markdown(
    '<div class="main-title">🤖 Smart PDF RAG Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">AI Powered PDF Question Answering System using LangChain + OpenRouter</div>',
    unsafe_allow_html=True
)

# SIDEBAR
with st.sidebar:

    st.header("📌 Project Information")

    st.write("""
    ### Technologies Used

    - Python
    - Streamlit
    - LangChain
    - OpenRouter API
    - GPT Model
    - RAG Architecture

    ### Features

    ✅ PDF Question Answering

    ✅ Context Based Responses

    ✅ Interactive UI

    ✅ Responsive Design

    ✅ AI Powered Retrieval
    """)

# OPENROUTER CLIENT
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# PDF LOADING
folder_path = "docs"
all_text = ""

for file in os.listdir(folder_path):

    if file.endswith(".pdf"):

        loader = PyPDFLoader(
            os.path.join(folder_path, file)
        )

        docs = loader.load()

        for doc in docs:
            all_text += doc.page_content

# TEXT SPLITTING
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_text(all_text)

# CHAT CONTAINER
st.markdown('<div class="chat-box">', unsafe_allow_html=True)

question = st.text_input(
    "💬 Ask a question from your PDF documents"
)

ask_button = st.button("🚀 Generate Answer")

st.markdown('</div>', unsafe_allow_html=True)

# ANSWER GENERATION
if ask_button and question:

    with st.spinner("🤖 AI is analyzing your PDF..."):

        time.sleep(1)

        relevant_chunks = []

        for chunk in chunks:

            if any(word.lower() in chunk.lower() for word in question.split()):

                relevant_chunks.append(chunk)

        if len(relevant_chunks) == 0:
            relevant_chunks = chunks[:3]

        relevant_text = "\n".join(relevant_chunks[:3])

        prompt = f"""
        Answer the question based only on the PDF content below.

        PDF Content:
        {relevant_text}

        Question:
        {question}
        """

        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        answer = response.choices[0].message.content

    st.markdown(
        f'''
        <div class="answer-box">
        <h3>🧠 AI Answer</h3>
        <p>{answer}</p>
        </div>
        ''',
        unsafe_allow_html=True
    )

# FOOTER
st.markdown("---")

st.markdown(
    """
    <center>
    <h4>✨ Developed using Streamlit + LangChain + OpenRouter ✨</h4>
    </center>
    """,
    unsafe_allow_html=True
)