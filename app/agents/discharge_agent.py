# app/agents/discharge_agent.py

from app.agents.llm import get_llm
from app.utils.clean import clean_json
import json
import logging

logger = logging.getLogger(__name__)

llm = get_llm()

def discharge_agent_node(state):
    pages = state.get("discharge_pages", [])

    if not pages:
        return {"discharge_data": {}}

    logger.info(f"--- Processing Discharge Pages ({len(pages)} pages) ---")
    text = "\n".join(pages)

    prompt = f"""
Extract in JSON:
- diagnosis
- admission_date
- discharge_date
- doctor_name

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
        logger.info(" Successfully extracted Discharge data")
        return {"discharge_data": data}
    except Exception as e:
        logger.error(f" Error in Discharge agent: {str(e)}")
        raw_content = locals().get('content', '')
        return {"discharge_data": {"raw": raw_content}}