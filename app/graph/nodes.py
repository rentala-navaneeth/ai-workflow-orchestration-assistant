from app.graph.state import WorkflowState

from app.services.rag_service import generate_rag_response
from app.memory.memory_store import memory
from app.services.llm_service import get_llm

from app.tools.calculator_tool import calculator_tool
from app.tools.kb_stats_tool import kb_stats_tool
from app.tools.document_tool import document_tool


def router_node(
    state: WorkflowState
):

    question = state["question"].lower()

    retrieval_keywords = [
        "leave",
        "policy",
        "employee",
        "benefit",
        "handbook"
    ]

    memory_keywords = [
        "history",
        "conversation",
        "summarize"
    ]

    tool_keywords = [
        "calculate",
        "chunks",
        "documents"
    ]

    if any(
        keyword in question
        for keyword in retrieval_keywords
    ):

        return {
            "route": "retrieval"
        }

    if any(
        keyword in question
        for keyword in memory_keywords
    ):

        return {
            "route": "memory"
        }

    if any(
        keyword in question
        for keyword in tool_keywords
    ):

        return {
            "route": "tool"
        }

    return {
        "route": "general"
    }


def retrieval_node(
    state
):

    result = generate_rag_response(
        state["question"]
    )

    return {
        "answer":
        result["answer"]
    }


def memory_node(
    state
):

    history = memory.get_history()

    if not history:

        return {
            "answer":
            "No conversation history available."
        }

    summary = "\n".join(
        [
            f"{msg['role']}: {msg['content']}"
            for msg in history[-10:]
        ]
    )

    return {
        "answer":
        summary
    }


def general_node(
    state
):

    llm = get_llm()

    response = llm.invoke(
        state["question"]
    )

    return {
        "answer":
        response.content
    }


def tool_node(
    state
):

    question = (
        state["question"]
        .lower()
    )

    if "chunks" in question:

        return {
            "answer":
            kb_stats_tool()
        }

    if "documents" in question:

        return {
            "answer":
            document_tool()
        }

    if "calculate" in question:

        expression = (
            question
            .replace(
                "calculate",
                ""
            )
            .strip()
        )

        return {
            "answer":
            calculator_tool(
                expression
            )
        }

    return {
        "answer":
        "No matching tool found."
    }