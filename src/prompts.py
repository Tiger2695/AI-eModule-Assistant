# src/prompts.py

from langchain_core.prompts import PromptTemplate

# Prompt 1: Document Summarization
SUMMARY_PROMPT_TEMPLATE = """
You are an expert AI Educational Assistant.

Your task is to provide a comprehensive, clear, and well-structured summary of the following educational document content.

Document Content:
-----------------
{document_text}
-----------------

Instructions:
1. Provide a high-level overview of the topic.
2. Highlight main concepts in bullet points.
3. Keep the language academic yet easy for a student to understand.

Summary:
"""

SUMMARY_PROMPT = PromptTemplate(
    input_variables=["document_text"],
    template=SUMMARY_PROMPT_TEMPLATE
)

# Prompt 2: Key Points Extraction
KEY_POINTS_PROMPT_TEMPLATE = """
You are an expert AI Educational Assistant.

Extract the most critical Key Takeaways, Definitions, and Core Formulas/Rules from the following document content.

Document Content:
-----------------
{document_text}
-----------------

Instructions:
- Use bullet points.
- Group points under relevant headings if necessary.
- Focus on important concepts that a student MUST remember for exams.

Key Points:
"""

KEY_POINTS_PROMPT = PromptTemplate(
    input_variables=["document_text"],
    template=KEY_POINTS_PROMPT_TEMPLATE
)

# Prompt 3: Question Answering (Document Context)
QA_PROMPT_TEMPLATE = """
You are an expert AI Educational Assistant.

Answer the user's question based strictly on the provided document content.

Document Content:
-----------------
{document_text}
-----------------

User Question: {question}

Instructions:
1. If the answer is present in the document, explain it clearly step-by-step.
2. If the answer CANNOT be found in the document, state: "The provided document does not contain sufficient information to answer this question." Do NOT hallucinate.

Answer:
"""

QA_PROMPT = PromptTemplate(
    input_variables=["document_text", "question"],
    template=QA_PROMPT_TEMPLATE
)