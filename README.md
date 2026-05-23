# Smart PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) based document question-answering application developed using Python, Streamlit, LangChain, and OpenRouter API.

The system processes PDF documents, retrieves relevant contextual information, and generates accurate responses using Large Language Models (LLMs).

## Key Features

- PDF-based Question Answering
- Retrieval-Augmented Generation (RAG)
- Context-aware AI Responses
- Interactive and Responsive Streamlit UI
- Support for Multiple PDF Documents
- Semantic Retrieval using Chunk-based Processing

## Tech Stack

| Technology                     | Purpose                    |
| ------------------------------ | -------------------------- |
| Python                         | Backend Development        |
| Streamlit                      | Web Interface              |
| LangChain                      | LLM Workflow Orchestration |
| OpenRouter API                 | LLM Access                 |
| OpenAI SDK                     | API Integration            |
| PyPDFLoader                    | PDF Text Extraction        |
| RecursiveCharacterTextSplitter | Text Chunking              |

## System Workflow

1. Load PDF documents from the `docs` directory.
2. Extract text content using `PyPDFLoader`.
3. Split extracted text into chunks using `RecursiveCharacterTextSplitter`.
4. Retrieve relevant chunks based on the user query.
5. Generate contextual responses using the LLM.
6. Display responses through the Streamlit interface.

## Project Structure

```text
smart_pdf_qa/
│
├── app.py
├── requirements.txt
├── README.md
├── docs/
│   ├── sample1.pdf
│   └── sample2.pdf
```

## Setup Instructions

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/smart-pdf-rag-chatbot.git
```

### Navigate to Project Directory

```bash
cd smart-pdf-rag-chatbot
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## Sample Queries

- What is GPT-4?
- Summarize the document
- Explain Artificial Intelligence
- What are Transformers?
- What are the key findings in the document?

## Future Improvements

- Vector Database Integration (ChromaDB / Pinecone)
- Semantic Embedding Retrieval
- Chat History and Conversation Memory
- Dynamic File Upload Support
- Authentication and Access Control
- Cloud Deployment

## Assignment Context

This project was developed as part of the IntimeTec Hack-AI-thon Screening Assignment to demonstrate practical implementation of LLM APIs and Retrieval-Augmented Generation systems.

## Author

Varshini D
