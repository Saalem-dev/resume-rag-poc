import streamlit as st

from rag import process_resume, ask_question

st.set_page_config(
    page_title="Resume RAG Chatbot",
    page_icon="📄",
    layout="wide",
)

st.title("📄 Resume RAG Chatbot")
st.caption("Upload a resume and ask questions about it.")

# -------------------------------
# Session State
# -------------------------------
if "resume_processed" not in st.session_state:
    st.session_state.resume_processed = False

if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------------
# Sidebar
# -------------------------------
with st.sidebar:
    st.header("Upload Resume")

    uploaded_file = st.file_uploader(
        "Choose a PDF or DOCX file",
        type=["pdf", "docx"],
    )

    if uploaded_file is not None:
        if st.button("Process Resume", use_container_width=True):

            with st.spinner("Processing resume..."):

                success, message = process_resume(uploaded_file)

                if success:
                    st.session_state.resume_processed = True
                    st.session_state.messages = []
                    st.success(message)
                else:
                    st.error(message)

# -------------------------------
# Chat Section
# -------------------------------
st.subheader("Ask Questions")

if not st.session_state.resume_processed:
    st.info("Upload and process a resume to begin.")
    st.stop()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Ask something about the resume..."):

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = ask_question(prompt)

            st.markdown(response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response,
        }
    )