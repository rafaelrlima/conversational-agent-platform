"""MVP 2 router. Preserve the existing Conversational Agent."""

import re

from datetime import date

from fastapi import APIRouter, HTTPException, Query
from psycopg import Error as DatabaseError
from pydantic import BaseModel, Field

from .schemas import (
    HeadcountResponse,
    TurnoverResponse,
    SalaryAnalysisResponse,
)

from .service import (
    get_headcount,
    get_turnover,
    get_salary_analysis,
)


from .agent import ask_analytics


router = APIRouter(
    prefix="/api/v1/analytics",
    tags=["People Analytics"]
)


MIN_MONTH = date(2024, 11, 1)
MAX_MONTH = date(2026, 10, 1)


def validate_month(month: str) -> date:

    if not re.fullmatch(
        r"\d{4}-(0[1-9]|1[0-2])",
        month
    ):
        raise HTTPException(
            status_code=422,
            detail="month must use YYYY-MM"
        )

    start = date(
        int(month[:4]),
        int(month[5:]),
        1
    )

    if not MIN_MONTH <= start <= MAX_MONTH:
        raise HTTPException(
            status_code=422,
            detail="Month outside synthetic dataset range"
        )

    return start


@router.get(
    "/headcount",
    response_model=HeadcountResponse
)
def headcount(
    month: str = Query(
        default="2026-10",
        description="YYYY-MM"
    )
):

    start = validate_month(month)

    try:
        return get_headcount(start)

    except LookupError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc)
        ) from exc

    except (DatabaseError, RuntimeError, ValueError) as exc:
        raise HTTPException(
            status_code=503,
            detail="Analytics database unavailable"
        ) from exc


@router.get(
    "/turnover",
    response_model=TurnoverResponse
)
def turnover(
    month: str = Query(
        default="2026-10",
        description="YYYY-MM"
    )
):

    start = validate_month(month)

    try:
        return get_turnover(start)

    except LookupError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc)
        ) from exc

    except (DatabaseError, RuntimeError, ValueError) as exc:
        raise HTTPException(
            status_code=503,
            detail="Analytics database unavailable"
        ) from exc


@router.get(
    "/salary",
    response_model=SalaryAnalysisResponse
)
def salary(
    month: str = Query(
        default="2026-10",
        description="YYYY-MM"
    )
):

    start = validate_month(month)

    try:
        return get_salary_analysis(start)

    except LookupError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc)
        ) from exc

    except (DatabaseError, RuntimeError, ValueError) as exc:
        raise HTTPException(
            status_code=503,
            detail="Analytics database unavailable"
        ) from exc




class AnalyticsQuestion(BaseModel):
    question: str = Field(
        min_length=3,
        max_length=500
    )


@router.post("/ask")
def ask(question: AnalyticsQuestion):

    try:
        return ask_analytics(question.question)

    except ValueError as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc)
        ) from exc