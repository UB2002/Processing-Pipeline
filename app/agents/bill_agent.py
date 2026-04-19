# app/agents/bill_agent.py

from app.agents.llm import get_llm
from app.utils.clean import clean_json
import json
import logging

logger = logging.getLogger(__name__)

llm = get_llm()

def bill_agent_node(state):
    pages = state.get("bill_pages", [])

    if not pages:
        return {"bill_data": {}}

    logger.info(f"--- Processing Bill Pages ({len(pages)} pages) ---")
    text = "\n".join(pages)

    prompt = f"""
Extract all bill items and total.

Return JSON:
{{
  "items": [
    {{
      "name": "",
      "cost": number
    }}
  ],
  "total": number
}}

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
        logger.info(f" Successfully extracted {len(data.get('items', []))} bill items")
        return {"bill_data": data}
    except Exception as e:
        logger.error(f" Error in Bill agent: {str(e)}")
        raw_content = locals().get('content', '')
        return {"bill_data": {"raw": raw_content}}