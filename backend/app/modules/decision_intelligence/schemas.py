from datetime import date
from pydantic import BaseModel


class DepartmentHeadcount(BaseModel):
    department_code: str
    department_name: str
    headcount: int


class HeadcountResponse(BaseModel):
    metric: str
    period: str
    reference_date: date
    total: int
    source: str
    synthetic_data: bool
    data: list[DepartmentHeadcount]
