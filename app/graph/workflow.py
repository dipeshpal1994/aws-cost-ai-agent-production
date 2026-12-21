
from langgraph.graph import StateGraph
from app.graph.state import CostState

graph = StateGraph(CostState)

def route(state):
    return "notify" if state.get("anomaly_detected") else "persist"

graph.add_conditional_edges("analyze", route)
workflow = graph.compile()
