import streamlit as st
import base64
from mercury import SummaryGenerator, API_URL

def render_main_content(processor):
    """Renders the main content of the application."""
    # Create layout
    col1, col2 = st.columns([3, 1])

    with col1:
        # Main upload interface
        uploaded_file = st.file_uploader(
            "Upload PDF Document",
            type=['pdf'],
            help="Upload a PDF file for comprehensive analysis including text, images, diagrams, and charts"
        )

    if uploaded_file is not None:
        API_KEY = st.session_state.get("api_key")
        if not API_KEY:
            st.error("❌ Mercury API Key is not set. Please enter it in the sidebar.")
        else:
            # Display file information
            file_size_mb = uploaded_file.size / (1024 * 1024)
            st.info(f"📄 **File:** {uploaded_file.name} | **Size:** {file_size_mb:.2f} MB")

            summarizer = SummaryGenerator(API_KEY, API_URL)

            with st.spinner("🔍 Extracting content from PDF... This may take a moment for large files."):
                # Process the PDF
                content = processor.extract_content_from_pdf(uploaded_file)

                if content is None:
                    st.error("❌ Failed to process the PDF document.")
                else:
                    # Display processing results
                    st.success("✅ PDF processed successfully!")

                    # Show extraction statistics
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("📝 Text Length", f"{len(content['text']):,}")
                    with col2:
                        st.metric("🖼️ Images Found", len(content.get('images', [])))
                    with col3:
                        st.metric("📊 Tables Found", len(content.get('tables', [])))
                    with col4:
                        st.metric("📄 Total Pages", content['metadata'].get('total_pages', 0))

                    # Show document metadata
                    metadata = content.get('metadata', {})
                    if metadata.get('title') or metadata.get('author'):
                        st.markdown("### 📋 Document Information")
                        if metadata.get('title'):
                            st.write(f"**Title:** {metadata['title']}")
                        if metadata.get('author'):
                            st.write(f"**Author:** {metadata['author']}")
                        if metadata.get('subject'):
                            st.write(f"**Subject:** {metadata['subject']}")

                    # Generate comprehensive summary
                    with st.spinner("🤖 Generating comprehensive analysis and summary..."):
                        summary = summarizer.generate_comprehensive_summary(content)

                        if summary:
                            st.success("✅ Analysis completed successfully!")

                            # Display the summary with formatting
                            st.markdown("---")
                            st.markdown("# 📊 Comprehensive Document Analysis")
                            st.markdown(summary)

                            # Display extracted visual content
                            if content.get('images'):
                                with st.expander(f"🖼️ View Extracted Images ({len(content['images'])} found)"):
                                    cols = st.columns(2)
                                    for i, img in enumerate(content['images'][:6]):  # Show first 6 images
                                        try:
                                            img_data = base64.b64decode(img['data'])
                                            with cols[i % 2]:
                                                st.image(img_data,
                                                    caption=f"Page {img['page']} - Image {img['index']} ({img['format'].upper()})",
                                                    width='stretch')
                                        except Exception as e:
                                            st.warning(f"Could not display image {i+1}: {e}")

                            # Display extracted tables
                            if content.get('tables'):
                                with st.expander(f"📊 View Extracted Tables ({len(content['tables'])} found)"):
                                    for table in content['tables'][:3]:  # Show first 3 tables
                                        st.markdown(f"**Table {table['table_num']} from Page {table['page']}:**")
                                        st.text(table['data'])
                                        st.markdown("---")

                            # Raw content preview
                            with st.expander("📝 Raw Text Content Preview"):
                                st.text_area("First 3000 characters of extracted text:",
                                           content['text'][:3000], height=300)
                        else:
                            st.error("❌ Failed to generate summary. Please try again.")
