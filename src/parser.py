# src/parser.py

from llama_parse import LlamaParse
from config import settings
from src.utils import load_cached_markdown, save_markdown_output

def parse_pdf_document(file_path: str, file_name: str) -> str:
    """
    Parses a PDF file using LlamaParse into structured Markdown.
    Uses local cache if the file was parsed previously.
    
    Args:
        file_path: Local file path of the uploaded PDF.
        file_name: Original name of the PDF file.
        
    Returns:
        str: Extracted document content in Markdown format.
    """
    # 1. Check local cache first (ROI: Saves API calls & speed up response)
    cached_content = load_cached_markdown(file_name)
    if cached_content:
        return cached_content

    # 2. Initialize LlamaParse with desired output format
    parser = LlamaParse(
        api_key=settings.LLAMA_PARSE_API_KEY,
        result_type="markdown",
        verbose=True
    )

    # 3. Parse document via LlamaParse cloud API
    documents = parser.load_data(file_path)
    
    # Combine content from all extracted pages
    full_markdown_text = "\n\n".join([doc.text for doc in documents])

    # 4. Save to local cache
    save_markdown_output(file_name, full_markdown_text)

    return full_markdown_text