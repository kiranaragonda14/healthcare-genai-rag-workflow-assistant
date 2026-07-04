# Healthcare GenAI RAG Workflow Assistant

A beginner-friendly Generative AI RAG-style assistant for healthcare workflow intelligence, supplier exception policy search, and source-grounded question answering.

## Project Overview

This project demonstrates how healthcare operations, procurement, and support teams can use a document-based assistant to search policy content and receive structured answers.

The current version uses Python, Streamlit, document loading, keyword-based retrieval, and source-grounded response generation. It is designed as a foundation that can later be upgraded with LangChain, FAISS, OpenAI/Azure OpenAI, RAGAS, LangSmith, Docker, and FastAPI.

## Business Problem

Healthcare operations teams often work with SOPs, supplier exception rules, policy documents, and workflow notes. Searching these manually can take time and may lead to inconsistent answers.

## Solution

This app reads a sample healthcare policy document and answers user questions using a simple RAG-style flow:

1. Load the healthcare policy document
2. Retrieve relevant policy text
3. Generate a structured answer
4. Show the source reference and retrieved context

## Features

- Healthcare workflow Q&A
- Supplier exception policy search
- Source-grounded answers
- Retrieved context display
- Streamlit user interface
- Beginner-friendly RAG architecture

## Tech Stack

- Python
- Streamlit
- Custom document loader
- Simple retrieval logic
- Source-grounded response generation
- Git and GitHub

## Project Structure

```text
healthcare-genai-rag-workflow-assistant/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── sample_docs/
│   └── healthcare_policy.txt
└── src/
    ├── document_loader.py
    └── rag_pipeline.py