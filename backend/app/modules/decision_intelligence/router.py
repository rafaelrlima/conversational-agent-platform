"""MVP 2 router. Include it in the EXISTING FastAPI app, do not replace MVP 1."""
import re
from datetime import date
from fastapi import APIRouter, HTTPException, Query
from psycopg import Error as DatabaseError
from .schemas import HeadcountResponse
from .service import get_headcount

from pydantic import BaseModel, Field
from .agent import ask_analytics

router = APIRouter(prefix='/api/v1/analytics', tags=['People Analytics'])


@router.get('/headcount', response_model=HeadcountResponse)
def headcount(month: str = Query(default='2026-10', description='YYYY-MM')):
    if not re.fullmatch(r'\d{4}-(0[1-9]|1[0-2])', month):
        raise HTTPException(status_code=422, detail='month must use YYYY-MM')
    start = date(int(month[:4]), int(month[5:]), 1)
    if not date(2024, 11, 1) <= start <= date(2026, 10, 1):
        raise HTTPException(status_code=422, detail='Month outside synthetic dataset range')
    try:
        return get_headcount(start)
    except LookupError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except (DatabaseError, RuntimeError, ValueError) as exc:
        # Never return database errors, credentials or connection strings to clients.
        raise HTTPException(status_code=503, detail='Analytics database unavailable') from exc


class AnalyticsQuestion(BaseModel):
    question: str = Field(min_length=3, max_length=500)


@router.post("/ask")
def ask(question: AnalyticsQuestion):

    try:
        return ask_analytics(question.question)

    except ValueError as exc:
        raise HTTPException(
            status_code=422,
            detail=str(exc)
        ) from exc