# Resume RAG Chatbot

A simple Resume Question Answering application built with:

- Streamlit
- LangChain
- Google Gemini API
- ChromaDB

## Features

- Upload PDF or DOCX resumes
- Ask questions about the uploaded resume
- Uses Retrieval-Augmented Generation (RAG)
- Google Gemini as the LLM
- ChromaDB for vector search

## Setup

### Clone

```bash
git clone <repo>
cd resume-rag-poc
```

### Install

```bash
pip install -r requirements.txt
```

### Create `.env`

```env
GOOGLE_API_KEY=your_api_key
```

### Run

```bash
streamlit run app.py
```

## Supported Files

- PDF
- DOCX

## Example Questions

- What is the candidate's name?
- What is the phone number?
- What are the skills?
- What companies has the candidate worked at?
- What is the education?
- What certifications are listed?