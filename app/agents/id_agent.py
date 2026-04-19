# app/agents/id_agent.py

from app.agents.llm import get_llm
from app.utils.clean import clean_json
import json
import logging

logger = logging.getLogger(__name__)

llm = get_llm()

def id_agent_node(state):
    pages = state.get("id_pages", [])

    if not pages:
        return {"id_data": {}}

    logger.info(f"--- Processing ID Pages ({len(pages)} pages) ---")
    text = "\n".join(pages)

    prompt = f"""
Extract the following in JSON format:
- patient_name
- dob
- id_number
- policy_number

Return ONLY valid JSON.

{text}
"""

    try:
        response = llm.invoke(prompt)
        
        # Robustly handle list content if returned by the new SDK
        content = response.content
        if isinstance(content, list):
            content = "".join([part.get("text", "") if isinstance(part, dict) else str(part) for part in content])

        content = clean_json(content)
        data = json.loads(content)
        logger.info(" Successfully extracted ID data")
        return {"id_data": data}
    except Exception as e:
        logger.error(f" Error in ID agent: {str(e)}")
        # If content exists but parsing failed, return raw
        raw_content = locals().get('content', '')
        return {"id_data": {"raw": raw_content}}