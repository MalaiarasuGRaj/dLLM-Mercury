import streamlit as st

def render_sidebar():
    """Renders the sidebar components."""
    st.sidebar.header("API Configuration")
    api_key_input = st.sidebar.text_input(
        "Enter your Mercury API Key",
        type="password",
        help="Get your API key from the Mercury dashboard.",
        value=st.session_state.get("api_key", "")
    )

    if api_key_input:
        st.session_state.api_key = api_key_input

    st.sidebar.markdown("### 🔧 System Status")
    if st.session_state.get("api_key"):
        st.sidebar.success("✅ API Key Configured")
    else:
        st.sidebar.error("❌ API Key Missing")
        st.sidebar.markdown("Please enter your API key above to begin.")

    st.sidebar.markdown("### 📊 Processing Capabilities")
    st.sidebar.info("""
    - **File Size**: Up to 100MB
    - **Pages**: Unlimited
    - **Images**: All formats
    - **Tables**: Auto-detected
    - **Languages**: Multi-language support
    """)
