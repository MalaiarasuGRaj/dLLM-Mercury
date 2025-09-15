import streamlit as st
import fitz  # PyMuPDF
from PIL import Image
import base64
from typing import Dict, Any
import io

class PDFProcessor:
    """Handles PDF processing and content extraction"""

    def __init__(self):
        pass

    def extract_content_from_pdf(self, pdf_file) -> Dict[str, Any]:
        """Extract text and images from PDF using PyMuPDF"""
        try:
            pdf_bytes = pdf_file.read()
            pdf_file.seek(0)  # Reset file pointer

            # Use PyMuPDF for comprehensive PDF processing
            pdf_document = fitz.open(stream=pdf_bytes, filetype="pdf")

            extracted_content = {
                'text': '',
                'images': [],
                'tables': [],
                'metadata': {
                    'total_pages': pdf_document.page_count,
                    'title': pdf_document.metadata.get('title', ''),
                    'author': pdf_document.metadata.get('author', ''),
                    'subject': pdf_document.metadata.get('subject', ''),
                    'creator': pdf_document.metadata.get('creator', ''),
                    'producer': pdf_document.metadata.get('producer', ''),
                    'creation_date': pdf_document.metadata.get('creationDate', ''),
                }

            }

            for page_num in range(pdf_document.page_count):
                page = pdf_document[page_num]

                # Extract text with better formatting
                text = page.get_text()
                if text.strip():
                    extracted_content['text'] += f"\n=== Page {page_num + 1} ===\n{text}\n"

                # Extract tables using PyMuPDF's table detection
                try:
                    tables = page.find_tables()
                    for table_num, table in enumerate(tables):
                        table_data = table.extract()
                        if table_data:
                            table_text = f"\n--- Table {table_num + 1} on Page {page_num + 1} ---\n"
                            for row in table_data:
                                table_text += " | ".join([str(cell) if cell else "" for cell in row]) + "\n"
                            extracted_content['tables'].append({
                                'page': page_num + 1,
                                'table_num': table_num + 1,
                                'data': table_text
                            })
                            extracted_content['text'] += table_text
                except Exception as e:
                    # Table extraction is optional, continue if it fails
                    pass

                # Extract images with better handling
                image_list = page.get_images(full=True)
                for img_index, img in enumerate(image_list):
                    try:
                        xref = img[0]
                        base_image = pdf_document.extract_image(xref)
                        image_bytes = base_image["image"]
                        image_ext = base_image["ext"]

                        # Convert to base64 for storage/display
                        img_base64 = base64.b64encode(image_bytes).decode()

                        # Get image dimensions and other metadata
                        try:
                            pil_image = Image.open(io.BytesIO(image_bytes))
                            width, height = pil_image.size
                        except:
                            width, height = 0, 0

                        extracted_content['images'].append({
                            'page': page_num + 1,
                            'index': img_index + 1,
                            'data': img_base64,
                            'format': image_ext,
                            'width': width,
                            'height': height,
                            'size': len(image_bytes)
                        })

                    except Exception as e:
                        st.warning(f"Could not extract image {img_index + 1} from page {page_num + 1}: {e}")

            pdf_document.close()
            return extracted_content

        except Exception as e:
            st.error(f"Error processing PDF: {str(e)}")
            return None
