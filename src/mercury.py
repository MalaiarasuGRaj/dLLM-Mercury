import streamlit as st
import requests
from typing import List, Dict, Any, Optional

API_URL = "https://api.inceptionlabs.ai/v1/chat/completions"

class SummaryGenerator:
    """Handles API communication and summary generation"""

    def __init__(self, api_key: str, api_url: str):
        self.api_key = api_key
        self.api_url = api_url

    def analyze_visual_content(self, images: List[Dict], tables: List[Dict]) -> str:
        """Generate analysis of visual content"""
        visual_analysis = ""

        if images:
            visual_analysis += f"VISUAL CONTENT FOUND:\n"
            visual_analysis += f"- {len(images)} image(s)/diagram(s) detected across the document\n"

            for img in images[:5]:  # Analyze first 5 images
                visual_analysis += f"- Image on page {img['page']}: {img['format'].upper()} format, "
                visual_analysis += f"{img['width']}x{img['height']} pixels, {img['size']:,} bytes\n"

            if len(images) > 5:
                visual_analysis += f"- Additional {len(images) - 5} images present in document\n"

        if tables:
            visual_analysis += f"\nTABULAR DATA FOUND:\n"
            visual_analysis += f"- {len(tables)} table(s) detected and extracted\n"
            for table in tables:
                visual_analysis += f"- Table {table['table_num']} on page {table['page']}\n"

        return visual_analysis

    def generate_comprehensive_summary(self, content: Dict[str, Any]) -> Optional[str]:
        """Generate a comprehensive summary including text and visual analysis"""
        if not content or not content.get('text'):
            return None

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }

        # Prepare the text content (limit to avoid token limits)
        text_content = content['text'][:15000]  # Increased limit for PDF content

        # Generate visual content analysis
        visual_analysis = self.analyze_visual_content(
            content.get('images', []),
            content.get('tables', [])
        )

        # Include metadata information
        metadata = content.get('metadata', {})
        doc_info = f'''
        DOCUMENT INFORMATION:
        - Total Pages: {metadata.get('total_pages', 'Unknown')}
        - Title: {metadata.get('title', 'Not specified')}
        - Author: {metadata.get('author', 'Not specified')}
        - Subject: {metadata.get('subject', 'Not specified')}
        '''

        # Create comprehensive prompt
        prompt = f'''
        Please analyze this PDF document and provide a comprehensive summary. The document contains both textual content and visual elements.

        {doc_info}

        {visual_analysis}

        DOCUMENT TEXT CONTENT:
        {text_content}

        Please provide a detailed analysis with the following sections:

        ## 1. EXECUTIVE SUMMARY
        Provide a comprehensive 2-3 paragraph overview of the document's main purpose, scope, and significance.

        ## 2. KEY FINDINGS & INSIGHTS
        - Main points, arguments, and conclusions
        - Important data, statistics, or evidence
        - Critical information and insights
        - Notable recommendations or outcomes

        ## 3. DOCUMENT STRUCTURE & ORGANIZATION
        - How the document is structured and organized
        - Main sections and their purposes
        - Flow of information and logical progression
        - Document type and intended audience

        ## 4. VISUAL CONTENT ANALYSIS
        - Description of images, diagrams, charts, or graphs present
        - Analysis of tables and data visualizations
        - How visual elements support the text content
        - Key insights from visual elements

        ## 5. DATA & EVIDENCE
        - Important numerical data, statistics, or measurements
        - Research findings or experimental results
        - Supporting evidence and citations
        - Quantitative and qualitative information

        ## 6. PRACTICAL APPLICATIONS
        - How this information can be used or applied
        - Target audience and relevance
        - Action items or next steps mentioned
        - Business, academic, or practical implications

        ## 7. DOCUMENT ASSESSMENT
        - Overall quality and comprehensiveness
        - Strengths and notable aspects
        - Any limitations or gaps identified
        - Professional assessment of the content

        Format your response with clear headers and bullet points. Be thorough and specific in your analysis.
        '''

        messages = [{"role": "user", "content": prompt}]

        data = {
            "model": "mercury-coder",
            "messages": messages,
            "max_tokens": 2500,
            "temperature": 0.3
        }

        try:
            response = requests.post(self.api_url, headers=headers, json=data)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except requests.exceptions.RequestException as e:
            st.error(f"API request failed: {e}")
            return None
        except (KeyError, IndexError) as e:
            st.error(f"Error parsing API response: {e}")
            return None
