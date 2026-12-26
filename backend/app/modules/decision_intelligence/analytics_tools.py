import re
import unicodedata

from datetime import date

from langchain_core.tools import tool

from .service import (
    get_headcount,
    get_turnover,
    get_salary_analysis,
)


MONTHS = {
    "janeiro": 1,
    "fevereiro": 2,
    "marco": 3,
    "abril": 4,
    "maio": 5,
    "junho": 6,
    "julho": 7,
    "agosto": 8,
    "setembro": 9,
    "outubro": 10,
    "novembro": 11,
    "dezembro": 12,
}


def normalize_text(value: str) -> str:

    value = unicodedata.normalize("NFKD", value)

    value = "".join(
        character
        for character in value
        if not unicodedata.combining(character)
    )

    return value.lower().strip()


def parse_month(value: str) -> date:

    normalized = normalize_text(value)

    # ISO format: YYYY-MM
    match = re.fullmatch(
        r"(\d{4})-(0[1-9]|1[0-2])",
        normalized
    )

    if match:
        return date(
            int(match.group(1)),
            int(match.group(2)),
            1
        )

    # Portuguese natural language
    match = re.fullmatch(
        r"([a-z]+)\s+de\s+(\d{4})",
        normalized
    )

    if match:

        month_name = match.group(1)
        year = int(match.group(2))

        if month_name in MONTHS:
            return date(
                year,
                MONTHS[month_name],
                1
            )

    raise ValueError(
        "Invalid period. Use YYYY-MM or 'outubro de 2026'."
    )


@tool
def get_headcount_tool(month: str) -> dict:
    """
    Retrieve headcount by department for a specific month.

    The month must be provided as YYYY-MM.
    Example: 2026-10.
    """

    reference_month = parse_month(month)

    if not (
        date(2024, 11, 1)
        <= reference_month
        <= date(2026, 10, 1)
    ):
        raise ValueError(
            "Period outside the available synthetic dataset."
        )

    result = get_headcount(reference_month)

    return result.model_dump(mode="json")

@tool
def get_turnover_tool(month: str) -> dict:
    """
    Retrieve employee turnover and termination metrics
    by department for a reporting month.

    Use YYYY-MM format, for example 2026-10.
    """

    reference_month = parse_month(month)

    if not (
        date(2024, 11, 1)
        <= reference_month
        <= date(2026, 10, 1)
    ):
        raise ValueError(
            "Period outside the available synthetic dataset."
        )

    result = get_turnover(reference_month)

    return result.model_dump(mode="json")

@tool
def get_salary_analysis_tool(month: str) -> dict:
    """
    Retrieve monthly salary analytics by department.

    Use this tool for:
    - Average monthly salary.
    - Monthly salary run rate.
    - Salary comparisons between departments.

    The month must use YYYY-MM.
    Example: 2026-10.
    """

    reference_month = parse_month(month)

    if not (
        date(2024, 11, 1)
        <= reference_month
        <= date(2026, 10, 1)
    ):
        raise ValueError(
            "Period outside the available synthetic dataset."
        )

    result = get_salary_analysis(reference_month)

    return result.model_dump(mode="json")