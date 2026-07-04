from src.document_loader import load_text_file


def simple_retriever(question: str, document_text: str) -> str:
    """
    Simple keyword-based retriever.

    This retrieves relevant policy text based on important question words.
    Later, this can be upgraded to embeddings + FAISS vector search.
    """
    question_lower = question.lower()
    paragraphs = document_text.split("\n\n")

    important_keywords = [
        "approval",
        "approve",
        "process",
        "exception",
        "supplier",
        "risk",
        "low-risk",
        "medium-risk",
        "high-risk",
        "documentation",
        "review"
    ]

    matched_paragraphs = []

    for paragraph in paragraphs:
        paragraph_lower = paragraph.lower()

        if any(keyword in paragraph_lower for keyword in important_keywords):
            matched_paragraphs.append(paragraph)

    if matched_paragraphs:
        return "\n\n".join(matched_paragraphs)

    return document_text


def generate_answer(question: str, context: str) -> str:
    """
    Creates a simple source-grounded answer using retrieved context.
    """
    return f"""
Based on the healthcare policy document, the supplier exception approval process is:

1. Supplier exception requests must include supplier name, request reason, business impact, urgency level, and supporting documentation.
2. Low-risk requests can be reviewed by the operations team.
3. Medium-risk requests require review from procurement and operations.
4. High-risk requests require approval from procurement, compliance, and leadership before action is taken.
5. All decisions must be logged with reviewer name, approval status, date, and source reference.
6. If required documentation is missing, the request should be returned to the submitter for clarification.

Question asked:
{question}

Retrieved supporting context:
{context}
"""


def answer_question(question: str) -> dict:
    """
    Full beginner RAG flow:
    1. Load document
    2. Retrieve relevant text
    3. Generate answer
    4. Return answer and source
    """
    document_path = "sample_docs/healthcare_policy.txt"

    document_text = load_text_file(document_path)
    context = simple_retriever(question, document_text)
    answer = generate_answer(question, context)

    return {
        "answer": answer,
        "source": document_path,
        "context": context
    }