from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, END

from app.agents.segregator import segregator_node
from app.agents.id_agent import id_agent_node
from app.agents.discharge_agent import discharge_agent_node
from app.agents.bill_agent import bill_agent_node

# Define proper state schema
class State(TypedDict, total=False):
    claim_id: str
    pages: List[Dict[str, Any]]
    id_pages: List[str]
    discharge_pages: List[str]
    bill_pages: List[str]
    id_data: Dict[str, Any]
    discharge_data: Dict[str, Any]
    bill_data: Dict[str, Any]
    final_output: Dict[str, Any]


def aggregator_node(state):
    return {
        "final_output": {
            "id_data": state.get("id_data", {}),
            "discharge_data": state.get("discharge_data", {}),
            "bill_data": state.get("bill_data", {})
        }
    }


def build_graph():
    graph = StateGraph(State)

    graph.add_node("segregator", segregator_node)
    graph.add_node("id_agent", id_agent_node)
    graph.add_node("discharge_agent", discharge_agent_node)
    graph.add_node("bill_agent", bill_agent_node)
    graph.add_node("aggregator", aggregator_node)

    graph.set_entry_point("segregator")

    # Parallel branches
    graph.add_edge("segregator", "id_agent")
    graph.add_edge("segregator", "discharge_agent")
    graph.add_edge("segregator", "bill_agent")

    # Merge
    graph.add_edge("id_agent", "aggregator")
    graph.add_edge("discharge_agent", "aggregator")
    graph.add_edge("bill_agent", "aggregator")

    graph.add_edge("aggregator", END)

    return graph.compile()