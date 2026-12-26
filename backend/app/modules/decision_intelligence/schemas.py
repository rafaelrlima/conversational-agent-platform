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


class DepartmentTurnover(BaseModel):
    department_code: str
    department_name: str
    opening_headcount: int
    closing_headcount: int
    terminations: int
    average_headcount: float
    turnover_pct: float


class TurnoverResponse(BaseModel):
    metric: str
    period: str
    reference_date: date
    total_terminations: int
    source: str
    synthetic_data: bool
    data: list[DepartmentTurnover]


class DepartmentSalary(BaseModel):
    department_code: str
    department_name: str
    employees_with_salary: int
    monthly_salary_run_rate_brl: float
    average_monthly_salary_brl: float


class SalaryAnalysisResponse(BaseModel):
    metric: str
    period: str
    reference_date: date
    total_employees: int
    total_monthly_salary_brl: float
    weighted_average_salary_brl: float
    source: str
    synthetic_data: bool
    data: list[DepartmentSalary]