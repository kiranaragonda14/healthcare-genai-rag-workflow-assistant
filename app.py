import streamlit as st
from src.rag_pipeline import answer_question

st.set_page_config(
    page_title="Healthcare GenAI RAG Workflow Assistant",
    page_icon="🩺",
    layout="wide"
)

st.title("Healthcare GenAI RAG Workflow Assistant")

st.write("""
This project demonstrates a Generative AI RAG assistant for healthcare workflow intelligence,
policy search, document summarization, and operations support.
""")

st.sidebar.title("Project Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "Ask Assistant", "Project Details"]
)

if page == "Home":
    st.header("Business Problem")
    st.write("""
    Healthcare operations teams work with many policy documents, SOPs, supplier rules,
    tickets, and workflow notes. Searching these documents manually takes time and can
    lead to inconsistent answers.
    """)

    st.header("Solution")
    st.write("""
    This app demonstrates how a RAG-based GenAI assistant can retrieve relevant document
    content and generate source-grounded answers for business users.
    """)

    st.header("Tech Stack")
    st.write("""
    Python, Streamlit, document loading, simple retrieval logic, and source-grounded answering.
    Future version can include LangChain, FAISS, OpenAI/Azure OpenAI, RAGAS, and LangSmith.
    """)

elif page == "Ask Assistant":
    st.header("Ask a Question")

    question = st.text_input(
        "Ask a healthcare workflow question:",
        placeholder="Example: What is the supplier exception approval process?"
    )

    if question:
        result = answer_question(question)

        st.subheader("AI Response")
        st.success(result["answer"])

        st.subheader("Source Reference")
        st.write(result["source"])

        with st.expander("Retrieved Context"):
            st.write(result["context"])

elif page == "Project Details":
    st.header("Project Details")

    st.subheader("Main Features")
    st.write("""
    - Healthcare workflow Q&A
    - Policy and SOP document search
    - Source-grounded answers
    - Beginner RAG-style retrieval
    - Future-ready design for LangChain, FAISS, OpenAI, Docker, RAGAS, and LangSmith
    """)

    st.subheader("Resume Alignment")
    st.write("""
    This project aligns with experience in Generative AI, RAG systems, Python backend development,
    healthcare workflow intelligence, data platforms, and production support.
    """)