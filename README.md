# dLLM-Mercury: Advanced PDF Summarizer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An advanced proof-of-concept PDF summarizer with visual analysis capabilities, built to demonstrate the power of diffusion large language models in understanding complex documents.

## 📖 Description

dLLM-Mercury is a Streamlit web application that provides comprehensive summaries of PDF documents. Unlike traditional text-only summarizers, this tool analyzes both the textual and visual content of a PDF, including images and tables, to generate a more holistic and insightful summary. It leverages the power of a large language model (LLM) to understand the content and provide a detailed analysis.

The application is designed with a modular and extensible architecture, making it easy to maintain and enhance.

## ✨ Features

*   **Comprehensive Summarization:** Generates detailed summaries of PDF documents.
*   **Visual Content Analysis:** Analyzes images and tables within the PDF to provide a richer summary.
*   **Interactive Web Interface:** A user-friendly web interface built with Streamlit.
*   **Modular Codebase:** The code is organized into modules for better readability and maintenance.
*   **API Key Management:** Securely manage your API key via the application's sidebar.

## 🛠️ Tech Stack

*   **Python:** The core programming language.
*   **Streamlit:** For building the interactive web application.
*   **PyMuPDF:** For extracting text, images, and tables from PDF documents.
*   **Pillow:** For image processing.
*   **Requests:** For making API calls to the language model.

## 📂 File Structure

The project is organized into the following directory structure:

```
.
├── src
│   ├── app.py              # Main application entry point
│   ├── sidebar.py          # Renders the sidebar UI
│   ├── mercury.py          # Handles communication with the Mercury API
│   ├── pdf_processing.py   # Handles PDF content extraction
│   ├── ui.py               # Sets up the main UI components
│   └── footer.py           # Renders the footer
├── requirements.txt        # Python dependencies
├── .gitignore              # Files and directories to be ignored by Git
└── README.md               # Project documentation
```

## 🚀 Getting Started

Follow these instructions to set up and run the project locally.

### Prerequisites

*   Python 3.8 or higher
*   A Mercury API key

### Installation

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/MalaiarasuGRaj/dLLM-Mercury.git
    cd dLLM-Mercury
    ```

2.  **Create and activate a virtual environment:**
    ```sh
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

### Usage

1.  **Run the Streamlit application:**
    ```sh
    streamlit run src/app.py
    ```

2.  **Open your browser:**
    Navigate to the local URL provided by Streamlit (usually `http://localhost:8501`).

3.  **Enter your API key:**
    In the sidebar, enter your Mercury API key.

4.  **Upload a PDF:**
    Drag and drop or browse to upload a PDF file.

5.  **View the summary:**
    The application will process the PDF and display a comprehensive summary.

## 📄 License

This project is licensed under the MIT License.
