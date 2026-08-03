from pathlib import Path
import uuid

from langchain_chroma import Chroma
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
)
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import (
    CHROMA_DB_DIR,
    UPLOAD_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    TOP_K_RESULTS,
    LLM_MODEL,
    EMBEDDING_MODEL,
    TEMPERATURE,
    GOOGLE_API_KEY,
)

from prompts import SYSTEM_PROMPT

# Global variables
rag_chain = None
vector_store = None


def load_document(file_path: Path):
    """Load PDF or DOCX."""

    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        loader = PyPDFLoader(str(file_path))
    elif suffix == ".docx":
        loader = Docx2txtLoader(str(file_path))
    else:
        raise ValueError("Unsupported file type.")

    return loader.load()


def format_docs(docs):
    """Combine retrieved chunks into a single string."""
    return "\n\n".join(doc.page_content for doc in docs)


def process_resume(uploaded_file):
    """
    Process uploaded resume and create a new RAG pipeline.
    """

    global rag_chain
    global vector_store

    try:
        # -----------------------------------
        # Reset previous chain
        # -----------------------------------

        rag_chain = None
        vector_store = None

        import gc
        gc.collect()

        # -----------------------------------
        # Ensure directories exist
        # -----------------------------------

        CHROMA_DB_DIR.mkdir(parents=True, exist_ok=True)
        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

        # Remove previous uploaded files only
        for file in UPLOAD_DIR.glob("*"):
            if file.is_file():
                file.unlink()

        # -----------------------------------
        # Save uploaded file
        # -----------------------------------

        file_path = UPLOAD_DIR / uploaded_file.name

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        # -----------------------------------
        # Load document
        # -----------------------------------

        documents = load_document(file_path)

        # -----------------------------------
        # Split document
        # -----------------------------------

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
        )

        chunks = splitter.split_documents(documents)

        # -----------------------------------
        # Embeddings
        # -----------------------------------

        embeddings = GoogleGenerativeAIEmbeddings(
            model=EMBEDDING_MODEL,
            google_api_key=GOOGLE_API_KEY,
        )

        # -----------------------------------
        # Unique collection for every upload
        # -----------------------------------

        collection_name = f"resume_{uuid.uuid4().hex}"

        vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            persist_directory=str(CHROMA_DB_DIR),
            collection_name=collection_name,
        )

        retriever = vector_store.as_retriever(
            search_kwargs={"k": TOP_K_RESULTS}
        )

        # -----------------------------------
        # Gemini LLM
        # -----------------------------------

        llm = ChatGoogleGenerativeAI(
            model=LLM_MODEL,
            temperature=TEMPERATURE,
            google_api_key=GOOGLE_API_KEY,
        )

        # -----------------------------------
        # Prompt
        # -----------------------------------

        prompt = ChatPromptTemplate.from_template(
            SYSTEM_PROMPT
        )

        # -----------------------------------
        # RAG Chain
        # -----------------------------------

        rag_chain = (
            {
                "context": retriever | format_docs,
                "question": RunnablePassthrough(),
            }
            | prompt
            | llm
            | StrOutputParser()
        )

        return True, "Resume processed successfully."

    except Exception as e:
        return False, str(e)


def ask_question(question: str):
    """
    Ask a question about the uploaded resume.
    """

    global rag_chain

    if rag_chain is None:
        return "Please upload and process a resume first."

    try:
        return rag_chain.invoke(question)

    except Exception as e:
        return f"Error: {e}"