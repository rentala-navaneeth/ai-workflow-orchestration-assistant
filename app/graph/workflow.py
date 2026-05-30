from langgraph.graph import StateGraph
from langgraph.graph import END

from app.graph.state import WorkflowState

from app.graph.nodes import (
    router_node,
    retrieval_node,
    memory_node,
    general_node,
    tool_node
)


graph = StateGraph(
    WorkflowState
)


graph.add_node(
    "router",
    router_node
)

graph.add_node(
    "retrieval",
    retrieval_node
)

graph.add_node(
    "memory",
    memory_node
)

graph.add_node(
    "general",
    general_node
)

graph.add_node(
    "tool",
    tool_node
)


graph.set_entry_point(
    "router"
)


def route_decision(
    state: WorkflowState
):

    return state["route"]


graph.add_conditional_edges(
    "router",
    route_decision,
    {
        "retrieval": "retrieval",
        "memory": "memory",
        "general": "general",
        "tool": "tool"
    }
)


graph.add_edge(
    "retrieval",
    END
)

graph.add_edge(
    "memory",
    END
)

graph.add_edge(
    "general",
    END
)

graph.add_edge(
    "tool",
    END
)


workflow = graph.compile()