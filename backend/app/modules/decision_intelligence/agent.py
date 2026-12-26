import os
import re
import unicodedata

from langchain_ollama import ChatOllama

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from .prompts import ANALYTICS_SYSTEM_PROMPT

from .analytics_tools import (
    get_headcount_tool,
    get_turnover_tool,
    get_salary_analysis_tool,
)


TOOLS = {
    "get_headcount_tool": get_headcount_tool,
    "get_turnover_tool": get_turnover_tool,
    "get_salary_analysis_tool": get_salary_analysis_tool,
}

def normalize_question(question: str) -> str:

    normalized = unicodedata.normalize(
        "NFKD",
        question
    )

    normalized = "".join(
        character
        for character in normalized
        if not unicodedata.combining(character)
    )

    return normalized.lower().strip()


def detect_intent(question: str) -> str | None:

    normalized = normalize_question(question)

    financial_terms = [
        "faturamento",
        "receita",
        "lucro",
        "revenue",
        "profit",
        "billing"
    ]

    if any(
        term in normalized
        for term in financial_terms
    ):
        return None

    salary_terms = [
        "salario",
        "salarios",
        "remuneracao",
        "remuneracoes",
        "folha salarial",
        "folha de pagamento",
        "salary",
        "payroll",
        "compensation",
    ]

    if any(
        term in normalized
        for term in salary_terms
    ):
        return "get_salary_analysis_tool"


    if any(
        term in normalized
        for term in [
            "turnover",
            "rotatividade",
            "desligamento",
            "demissao",
            "termination"
        ]
    ):
        return "get_turnover_tool"

    if any(
        term in normalized
        for term in [
            "headcount",
            "funcionarios",
            "colaboradores",
            "quadro de pessoal",
            "employee count"
        ]
    ):
        return "get_headcount_tool"

    return None

def ask_analytics(question: str) -> dict:

    expected_tool = detect_intent(question)

    if expected_tool is None:
        return {
            "answer": (
                "Essa pergunta está fora das capacidades "
                "analíticas disponíveis. Atualmente posso "
                "consultar headcount, turnover e desligamentos."
            ),
            "metric": None,
            "period": None,
            "source": None,
            "data": [],
            "visualization": None
        }


    model = ChatOllama(
        model="llama3.2",
        base_url=os.getenv(
            "OLLAMA_HOST",
            "http://localhost:11434"
        ),
        temperature=0
    )

    model_with_tools = model.bind_tools(
        list(TOOLS.values())
    )

    messages = [
        SystemMessage(content=ANALYTICS_SYSTEM_PROMPT),
        HumanMessage(content=question)
    ]

    response = model_with_tools.invoke(messages)

    if not response.tool_calls:
        return {
            "answer": str(response.content),
            "metric": None,
            "period": None,
            "source": None,
            "data": [],
            "visualization": None
        }

    tool_call = response.tool_calls[0]

    tool_name = tool_call["name"]

    if tool_name != expected_tool:
        raise ValueError(
            "Selected tool does not match the requested metric."
        )


    if tool_name not in TOOLS:
        raise ValueError(
            "Unsupported analytics tool"
        )

    result = TOOLS[tool_name].invoke(
        tool_call["args"]
    )

    metric = result["metric"]

    if metric == "headcount":

        answer = (
            f"O headcount em {result['period']} "
            f"foi de {result['total']} funcionários."
        )

        visualization = {
            "type": "bar",
            "x": "department_name",
            "y": "headcount"
        }

    elif metric == "turnover":

        answer = (
            f"Em {result['period']}, "
            f"foram registrados "
            f"{result['total_terminations']} desligamentos."
        )

        visualization = {
            "type": "bar",
            "x": "department_name",
            "y": "turnover_pct"
        }

    elif metric == "salary_analysis":

        answer = (
            f"Em {result['period']}, "
            f"a remuneração média mensal foi de "
            f"R$ {result['weighted_average_salary_brl']:,.2f}, "
            f"considerando {result['total_employees']} funcionários. "
            f"A remuneração mensal agregada foi de "
            f"R$ {result['total_monthly_salary_brl']:,.2f}."
        )

        visualization = {
            "type": "bar",
            "x": "department_name",
            "y": "average_monthly_salary_brl"
        }

    else:
        raise ValueError(
            "Unsupported analytics metric"
        )

    return {
        "answer": answer,
        "metric": metric,
        "period": result["period"],
        "source": result["source"],
        "data": result["data"],
        "visualization": visualization
    }