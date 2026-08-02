# src/utils.py

import os

UPLOAD_DIR = "uploads"
PARSED_DIR = "parsed_output"

def ensure_directories_exist() -> None:
    """Ensures that required local storage folders exist."""
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    os.makedirs(PARSED_DIR, exist_ok=True)

def save_uploaded_file(uploaded_file) -> str:
    """
    Saves an uploaded file from Streamlit to the local uploads directory.
    
    Args:
        uploaded_file: Streamlit UploadedFile object.
        
    Returns:
        str: Absolute or relative local path to the saved file.
    """
    ensure_directories_exist()
    file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)
    
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
        
    return file_path

def get_parsed_output_path(pdf_name: str) -> str:
    """
    Generates the corresponding parsed markdown file path for a PDF.
    
    Args:
        pdf_name: Name of the original PDF file.
        
    Returns:
        str: File path for the output markdown file.
    """
    ensure_directories_exist()
    base_name = os.path.splitext(pdf_name)[0]
    return os.path.join(PARSED_DIR, f"{base_name}.md")

def save_markdown_output(pdf_name: str, markdown_content: str) -> str:
    """
    Saves parsed Markdown text locally for caching purposes.
    
    Args:
        pdf_name: Original PDF filename.
        markdown_content: Extracted Markdown text.
        
    Returns:
        str: Path where markdown file is saved.
    """
    output_path = get_parsed_output_path(pdf_name)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(markdown_content)
    return output_path

def load_cached_markdown(pdf_name: str) -> str | None:
    """
    Loads previously parsed Markdown content if it exists locally.
    
    Args:
        pdf_name: Original PDF filename.
        
    Returns:
        str | None: Markdown string if file exists, else None.
    """
    output_path = get_parsed_output_path(pdf_name)
    if os.path.exists(output_path):
        with open(output_path, "r", encoding="utf-8") as f:
            return f.read()
    return None