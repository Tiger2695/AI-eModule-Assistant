# app.py

import streamlit as st
from src.utils import save_uploaded_file
from src.parser import parse_pdf_document
from src.chains import generate_summary, generate_key_points, answer_question

# ---------------------------------------------------------
# UI Helper Functions (Minimal Native Streamlit Implementation)
# ---------------------------------------------------------

def setup_page_config() -> None:
    st.set_page_config(
        page_title="AI eModule Assistant",
        page_icon="📚",
        layout="wide"
    )

def render_header() -> None:
    st.title("📚 AI eModule Assistant")
    st.caption("AI Product Engineering Learning Project")
    st.markdown("---")

def render_about_section() -> None:
    with st.expander("ℹ️ About this Project"):
        st.markdown("### About")
        st.write("""
        This project is built purely for learning AI Product Engineering concepts.

        It demonstrates how modern AI applications are architected using modular components while keeping the first version intentionally simple.
        """)
        
        st.markdown("### Architecture Flow")
        st.code("""
User
  ↓
Streamlit UI
  ↓
LlamaParse
  ↓
LangChain
  ↓
Google Gemini
  ↓
Response
        """, language="text")

        st.markdown("### Tech Stack")
        st.markdown("""
        • Python
        
        • Streamlit
        
        • LlamaParse
        
        • LangChain
        
        • Google Gemini
        
        • Docker
        """)

        st.markdown("### Current Version")
        st.markdown("""
        Version 1 focuses on:
        
        ✔ PDF Upload
        
        ✔ LlamaParse
        
        ✔ Summary
        
        ✔ Key Points
        
        ✔ Question Answering
        """)

        st.markdown("### Future Versions")
        st.markdown("""
        **V2** → RAG
        
        **V3** → Multiple Documents
        
        **V4** → Authentication
        
        **V5** → AI Agents
        """)

def render_sidebar() -> None:
    with st.sidebar:
        st.header("⚙️ System Status")
        st.success("LLM: Gemini 2.5 Flash Lite")
        st.info("Parser: LlamaParse")
        
        st.markdown("---")
        st.markdown("### 📌 Instructions")
        st.markdown("""
        1. Upload an NCERT PDF eModule.
        2. Click **Parse Document**.
        3. Explore Summary, Key Points, or Ask Questions!
        """)
        
        st.markdown("---")
        st.markdown("### 👨‍💻 Developer")
        st.write("**Chitransh Mankar**")
        st.write("**Project ID:** APE-001")
        st.write("**Version:** v1.0.0")
        st.write("**Status:** 🟢 Stable")

def render_footer() -> None:
    st.markdown("---")
    st.caption("""
    Built by Chitransh Mankar | AI Product Engineering Series | Version v1.0.0
    """)


# ---------------------------------------------------------
# Application Execution Pipeline
# ---------------------------------------------------------

# 1. Setup UI Layout
setup_page_config()
render_header()
render_about_section()
render_sidebar()

# 2. Initialize Session State Variables
if "parsed_text" not in st.session_state:
    st.session_state.parsed_text = None
if "current_file" not in st.session_state:
    st.session_state.current_file = None

# 3. File Upload Section
uploaded_file = st.file_uploader("Upload an NCERT eModule PDF", type=["pdf"])

if uploaded_file:
    # Reset state if a new file is uploaded
    if st.session_state.current_file != uploaded_file.name:
        st.session_state.parsed_text = None
        st.session_state.current_file = uploaded_file.name

    col1, col2 = st.columns([1, 4])
    with col1:
        parse_button = st.button("🚀 Parse Document", type="primary")

    if parse_button:
        with st.spinner("Parsing document... (This may take a few seconds)"):
            try:
                local_path = save_uploaded_file(uploaded_file)
                extracted_markdown = parse_pdf_document(local_path, uploaded_file.name)
                st.session_state.parsed_text = extracted_markdown
                st.success("Document parsed successfully!")
            except Exception as e:
                st.error(f"Error parsing document: {str(e)}")

# 4. Content Features (Clean User-Facing Tabs View)
if st.session_state.parsed_text:
    st.markdown("---")
    tab1, tab2, tab3 = st.tabs(["📝 Summary", "📌 Key Points", "❓ Q&A"])

    with tab1:
        st.subheader("Document Summary")
        if st.button("Generate Summary"):
            with st.spinner("Generating summary..."):
                summary_res = generate_summary(st.session_state.parsed_text)
                st.markdown(summary_res)

    with tab2:
        st.subheader("Key Takeaways & Formulas")
        if st.button("Extract Key Points"):
            with st.spinner("Extracting key points..."):
                key_points_res = generate_key_points(st.session_state.parsed_text)
                st.markdown(key_points_res)

    with tab3:
        st.subheader("Ask Questions about the Document")
        user_query = st.text_input("Enter your question based on the document:")
        if user_query:
            with st.spinner("Analyzing document content..."):
                qa_res = answer_question(st.session_state.parsed_text, user_query)
                st.markdown("### Answer:")
                st.write(qa_res)

    # 5. Developer Tools (Collapsed Expander at Bottom)
    st.markdown("---")
    with st.expander("🛠️ Developer Tools", expanded=False):
        st.subheader("Raw Extracted Markdown")
        st.caption("This view is provided for debugging and inspection of LlamaParse output.")
        st.text_area("Parsed Text", value=st.session_state.parsed_text, height=300)

# 6. Render Footer
render_footer()