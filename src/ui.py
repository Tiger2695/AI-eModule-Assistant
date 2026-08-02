# src/ui.py

import streamlit as st

def setup_page_config() -> None:
    """Configures Streamlit page title, icon, and layout."""
    st.set_page_config(
        page_title="AI eModule Assistant",
        page_icon="📚",
        layout="wide"
    )

def render_header() -> None:
    """Renders the top application header and project subtitle."""
    st.title("📚 AI eModule Assistant")
    st.caption("AI Product Engineering Learning Project")
    st.markdown("---")

def render_about_section() -> None:
    """Renders an expandable section describing the learning project."""
    with st.expander("ℹ️ About this Project"):
        st.write("""
        This is a learning project built to understand AI Product Engineering concepts.
        It demonstrates document processing and context-aware insights using:
        - **Streamlit** (UI Framework)
        - **LlamaParse** (Document Layout & Parsing Engine)
        - **LangChain** (Orchestration Framework)
        - **Google Gemini** (Large Language Model)
        - **Docker** (Containerization)
        """)

def render_sidebar() -> None:
    """Renders sidebar system status, developer metadata, and instructions."""
    with st.sidebar:
        st.header("⚙️ System Status")
        st.success("LLM: Gemini 2.5 Flash")
        st.info("Parser: LlamaParse")
        
        st.markdown("---")
        st.markdown("### 📌 Instructions")
        st.markdown("""
        1. Upload an NCERT PDF eModule.
        2. Click **Parse Document**.
        3. Explore Summary, Key Points, or Ask Questions!
        """)
        
        st.markdown("---")
        st.markdown("### 👨‍💻 Developer Info")
        st.write("**Built by:** Chitransh Mankar")
        st.write("**Version:** 1.0")

def render_footer() -> None:
    """Renders a simple, clean footer at the bottom of the page."""
    st.markdown("---")
    st.caption("Built by Chitransh Mankar | Version 1.0")