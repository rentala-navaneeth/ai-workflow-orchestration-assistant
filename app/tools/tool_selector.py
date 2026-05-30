import json

from app.services.llm_service import get_llm


def select_tool(
    question: str
):

    llm = get_llm()

    prompt = f"""
You are a tool routing assistant.

Available tools:

1. calculator
2. kb_stats
3. document_tool
4. document_summary

Return ONLY valid JSON.

Examples:

Question:
Compute 25 * 87

Response:
{{"tool":"calculator","expression":"25 * 87"}}

Question:
How many chunks are stored?

Response:
{{"tool":"kb_stats"}}

Question:
Which documents are loaded?

Response:
{{"tool":"document_tool"}}

Question:
Summarize loaded documents

Response:
{{"tool":"document_summary"}}

Question:
{question}
"""

    response = llm.invoke(prompt)

    try:

        return json.loads(
            response.content
        )

    except Exception:

        return {
            "tool": "unknown"
        }