from typing import TypedDict


class WorkflowState(TypedDict):

    question: str

    route: str

    answer: str

    tool_name: str