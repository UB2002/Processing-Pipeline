# app/utils/pdf_utils.py

from google import genai
import os
import logging
from dotenv import load_dotenv

logger = logging.getLogger(__name__)
load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def extract_text_from_pdf_gemini(file_path):
    """
    Send full PDF to Gemini and extract raw text
    """
    logger.info(f"📤 Sending PDF to Gemini for OCR: {os.path.basename(file_path)}")
    with open(file_path, "rb") as f:
        pdf_bytes = f.read()

    try:
        response = client.models.generate_content(
            model = "gemini-flash-lite-latest",
            # model="gemini-2.0-flash", # Note: Using 2.0-flash for OCR as requested in user's logic
            contents=[
                {
                    "text": """
    Extract ALL text from this PDF.

    IMPORTANT:
    - Preserve structure
    - Separate pages clearly using: === PAGE BREAK ===
    - Do not summarize
    - Return raw text only
    """
                },
                {
                    "inline_data": {
                        "mime_type": "application/pdf",
                        "data": pdf_bytes
                    }
                }
            ]
        )

        text = response.text if hasattr(response, "text") else ""
        return text
    except Exception as e:
        logger.error(f"❌ Gemini OCR failed: {str(e)}")
        return ""

def split_into_pages(text):
    """
    Fake page splitting using delimiter
    """
    raw_pages = text.split("=== PAGE BREAK ===")

    pages = []
    for i, p in enumerate(raw_pages):
        pages.append({
            "page_number": i,
            "text": p.strip()
        })

    return pages

def split_pdf_pages(file_path):
    logger.info("🚀 Starting Gemini FULL PDF OCR (No Poppler)")

    text = extract_text_from_pdf_gemini(file_path)

    if not text.strip():
        logger.error("❌ Gemini returned empty text or failed")
        return []

    pages = split_into_pages(text)
    logger.info(f"✅ Successfully extracted {len(pages)} pages via Gemini OCR")

    return pages