import streamlit as st

def setup_page():
    """Sets up the page configuration, title, and markdown."""
    st.set_page_config(
        page_title="PDF Summarizer with Visual Analysis",
        page_icon="📄",
        layout="wide"
    )

    st.title("📄 PDF Summarizer with Visual Analysis")
    st.markdown("Upload a PDF document to get a comprehensive summary with analysis of text, images, diagrams, and charts.")
