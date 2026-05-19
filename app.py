import streamlit as st
import tempfile

from utils.pdf_loader import load_pdf
from utils.embeddings import create_vectorstore
from utils.analyzer import analyze_resume
from utils.rag_pipeline import create_qa_chain

from langchain_groq import ChatGroq

st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)

st.title("AI Resume Analyzer + RAG Chatbot")

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

job_role = st.selectbox(
    "Select Job Role",
    [
        "Data Analyst",
        "Data Scientist",
        "Frontend Developer",
        "Backend Developer",
        "Full Stack Developer",
        "AI Engineer",
        "ML Engineer",
        "Cloud Engineer"
    ]
)

if uploaded_file:

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.read())
        pdf_path = tmp_file.name

    st.success("Resume Uploaded Successfully")

    resume_text = load_pdf(pdf_path)

    vectorstore = create_vectorstore(resume_text)

    # IMPORTANT BUTTON
    if st.button("Analyze Resume"):

        with st.spinner("Analyzing Resume..."):

            analysis = analyze_resume(
                resume_text,
                job_role
            )

            st.subheader("Resume Analysis Result")

            st.write(analysis)

            st.session_state.vectorstore = vectorstore

# RAG CHATBOT
if "vectorstore" in st.session_state:

    st.subheader("Ask Questions About Your Resume")

    user_question = st.text_input(
        "Ask anything about your resume"
    )

    if user_question:

        retriever = create_qa_chain(
            st.session_state.vectorstore
        )

        docs = retriever.invoke(user_question)

        context = "\n".join(
            [doc.page_content for doc in docs]
        )

        llm = ChatGroq(
            model_name="llama-3.3-70b-versatile",
            temperature=0
        )

        response = llm.invoke(
            f"""
            Answer the question based on the resume context.

            Resume Context:
            {context}

            Question:
            {user_question}
            """
        )

        st.write(response.content)