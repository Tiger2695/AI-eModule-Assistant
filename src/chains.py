# src/chains.py

from langchain_core.output_parsers import StrOutputParser
from src.llm import get_llm_instance
from src.prompts import SUMMARY_PROMPT, KEY_POINTS_PROMPT, QA_PROMPT

def generate_summary(document_text: str) -> str:
    """
    Executes the summarization pipeline over parsed document text.
    
    Args:
        document_text: Markdown/Text content of the document.
        
    Returns:
        str: Generated summary string.
    """
    llm = get_llm_instance(temperature=0.3)
    chain = SUMMARY_PROMPT | llm | StrOutputParser()
    
    return chain.invoke({"document_text": document_text})


def generate_key_points(document_text: str) -> str:
    """
    Executes the key points extraction pipeline over parsed document text.
    
    Args:
        document_text: Markdown/Text content of the document.
        
    Returns:
        str: Extracted key points string.
    """
    llm = get_llm_instance(temperature=0.2)
    chain = KEY_POINTS_PROMPT | llm | StrOutputParser()
    
    return chain.invoke({"document_text": document_text})


def answer_question(document_text: str, question: str) -> str:
    """
    Executes the Q&A pipeline over parsed document text and user question.
    
    Args:
        document_text: Markdown/Text content of the document.
        question: User query string.
        
    Returns:
        str: LLM response strictly based on context.
    """
    llm = get_llm_instance(temperature=0.1)  # Low temp for high accuracy/low hallucination
    chain = QA_PROMPT | llm | StrOutputParser()
    
    return chain.invoke({
        "document_text": document_text,
        "question": question
    })