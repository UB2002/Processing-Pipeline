# app/agents/segregator.py

from app.agents.llm import get_llm
import time
import logging

# Configure logging
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

llm = get_llm()

DOC_TYPES = [
    "claim_forms",
    "cheque_or_bank_details",
    "identity_document",
    "itemized_bill",
    "discharge_summary",
    "prescription",
    "investigation_report",
    "cash_receipt",
    "other"
]

def segregator_node(state):
    pages = state.get("pages", [])
    logger.info(f"--- Segregating {len(pages)} pages ---")

    id_pages = []
    discharge_pages = []
    bill_pages = []

    for page in pages:
        # Check if text is actually extracted
        text_preview = page['text'][:100].replace('\n', ' ')
        if not text_preview.strip():
            logger.warning(f"Page {page['page_number']} has NO TEXT (possibly a scanned image).")
        else:
            logger.info(f"📄 Processing Page {page['page_number']}: {text_preview[:50]}...")

        prompt = f"""
Classify this page into ONE of the following labels:
{DOC_TYPES}

Return ONLY the label.

Page Content:
{page['text'][:3000]}
"""
        # Delay to avoid 429 rate limits
        time.sleep(1)
        
        try:
            response = llm.invoke(prompt)
            
            # Robustly handle list content if returned by the new SDK
            content = response.content
            if isinstance(content, list):
                content = "".join([part.get("text", "") if isinstance(part, dict) else str(part) for part in content])
            
            label = content.strip().lower()
            logger.info(f" Page {page['page_number']} Classified as: {label}")

            if "identity" in label:
                id_pages.append(page["text"])
            elif "discharge" in label:
                discharge_pages.append(page["text"])
            elif "bill" in label:
                bill_pages.append(page["text"])
        except Exception as e:
            logger.error(f" Error processing page {page['page_number']}: {str(e)}")

    logger.info(f"---  Summary: ID={len(id_pages)}, Discharge={len(discharge_pages)}, Bill={len(bill_pages)} ---")

    return {
        "pages": pages,
        "id_pages": id_pages,
        "discharge_pages": discharge_pages,
        "bill_pages": bill_pages
    }