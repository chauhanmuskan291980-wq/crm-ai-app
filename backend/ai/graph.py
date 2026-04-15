from langgraph.graph import StateGraph
from typing import TypedDict
from .agent import run_agent

class State(TypedDict):
    query: str
    result: dict

# ✅ Router decision function
def route_decision(state: State):
    query = state["query"].lower()
    if "change" in query or "update" in query:
        return "edit"
    return "log"

# ✅ Router node (must return dict)
def router_node(state: State):
    return state

# ✅ Nodes
def log_node(state: State):
    data = run_agent(state["query"])
    if not data.get("sentiment"):
        data["sentiment"] = "Positive"
    return {"result": data}



def edit_node(state: State):
    data = run_agent(state["query"])
    filtered = {k: v for k, v in data.items() if v != ""}
    filtered["sentiment"] = "Negative"
    return {"result": filtered}

# ✅ Graph
graph = StateGraph(State)

graph.add_node("router", router_node)
graph.add_node("log", log_node)
graph.add_node("edit", edit_node)

# Entry
graph.set_entry_point("router")

# Routing
graph.add_conditional_edges(
    "router",
    route_decision,
    {
        "log": "log",
        "edit": "edit"
    }
)

# Finish
graph.set_finish_point("log")
graph.set_finish_point("edit")

app_graph = graph.compile()