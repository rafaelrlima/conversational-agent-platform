import os

from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

from .prompts import ANALYTICS_SYSTEM_PROMPT
from .analytics_tools import get_headcount_tool


def ask_analytics(question: str) -> dict:

    model = ChatOllama(
        model="llama3.2",
        base_url=os.getenv(
            "OLLAMA_HOST",
            "http://localhost:11434"
        ),
        temperature=0
    )

    tools = [get_headcount_tool]

    model_with_tools = model.bind_tools(tools)

    messages = [
        SystemMessage(content=ANALYTICS_SYSTEM_PROMPT),
        HumanMessage(content=question)
    ]

    response = model_with_tools.invoke(messages)

    if not response.tool_calls:
        return {
            "answer": str(response.content),
            "metric": None,
            "source": None,
            "data": [],
            "visualization": None
        }

    tool_call = response.tool_calls[0]

    if tool_call["name"] != "get_headcount_tool":
        raise ValueError("Unsupported analytics tool")

    result = get_headcount_tool.invoke(
        tool_call["args"]
    )

    return {
        "answer": (
            f"O headcount em {result['period']} "
            f"foi de {result['total']} funcionários."
        ),
        "metric": result["metric"],
        "period": result["period"],
        "source": result["source"],
        "data": result["data"],
        "visualization": {
            "type": "bar",
            "x": "department_name",
            "y": "headcount"
        }
    }