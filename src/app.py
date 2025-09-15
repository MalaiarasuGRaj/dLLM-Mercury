import streamlit as st
from pdf_processing import PDFProcessor
from ui import setup_page
from sidebar import render_sidebar
from main_content import render_main_content
from footer import render_footer

def main():
    """Main function to run the Streamlit application."""
    setup_page()
    render_sidebar()

    processor = PDFProcessor()
    render_main_content(processor)

    render_footer()

if __name__ == "__main__":
    main()
