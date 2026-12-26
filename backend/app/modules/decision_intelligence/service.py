"""Whitelisted metric queries only. No LLM-generated SQL is executed."""

from datetime import date

from .database import connect_analytics

from .schemas import (
    DepartmentHeadcount,
    HeadcountResponse,
    DepartmentTurnover,
    TurnoverResponse,
)


HEADCOUNT_SQL = """
SELECT
    department_code,
    department_name,
    headcount,
    month_end
FROM analytics.vw_headcount
WHERE month_start = %s
ORDER BY headcount DESC, department_name
"""


TURNOVER_SQL = """
SELECT
    department_code,
    department_name,
    opening_headcount,
    closing_headcount,
    terminations,
    average_headcount,
    turnover_pct,
    month_end
FROM analytics.vw_turnover
WHERE month_start = %s
ORDER BY turnover_pct DESC, department_name
"""


def get_headcount(month_start: date) -> HeadcountResponse:

    with connect_analytics() as conn:
        with conn.cursor() as cur:
            cur.execute(HEADCOUNT_SQL, (month_start,))
            rows = cur.fetchall()

    if not rows:
        raise LookupError(
            "No headcount data for the requested month"
        )

    return HeadcountResponse(
        metric="headcount",
        period=month_start.strftime("%Y-%m"),
        reference_date=rows[0]["month_end"],
        total=sum(row["headcount"] for row in rows),
        source="analytics.vw_headcount",
        synthetic_data=True,
        data=[
            DepartmentHeadcount(**row)
            for row in rows
        ],
    )


def get_turnover(month_start: date) -> TurnoverResponse:

    with connect_analytics() as conn:
        with conn.cursor() as cur:
            cur.execute(TURNOVER_SQL, (month_start,))
            rows = cur.fetchall()

    if not rows:
        raise LookupError(
            "No turnover data for the requested month"
        )

    return TurnoverResponse(
        metric="turnover",
        period=month_start.strftime("%Y-%m"),
        reference_date=rows[0]["month_end"],
        total_terminations=sum(
            row["terminations"]
            for row in rows
        ),
        source="analytics.vw_turnover",
        synthetic_data=True,
        data=[
            DepartmentTurnover(**row)
            for row in rows
        ],
    )