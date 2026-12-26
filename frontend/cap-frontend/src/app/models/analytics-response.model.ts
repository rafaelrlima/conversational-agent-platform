export interface HeadcountDepartment {
  department_code: string;
  department_name: string;
  headcount: number;
}

export interface TurnoverDepartment {
  department_code: string;
  department_name: string;
  opening_headcount: number;
  closing_headcount: number;
  terminations: number;
  average_headcount: number;
  turnover_pct: number;
}

export interface SalaryDepartment {
  department_code: string;
  department_name: string;
  employees_with_salary: number;
  monthly_salary_run_rate_brl: number;
  average_monthly_salary_brl: number;
}

export interface AnalyticsVisualization {
  type: string;
  x: string;
  y: string;
}

export interface AnalyticsResponse {
  answer: string;
  metric: 'headcount' | 'turnover' | 'salary_analysis' | null;
  period: string | null;
  source: string | null;
  data:
  | HeadcountDepartment[]
  | TurnoverDepartment[]
  | SalaryDepartment[];
  visualization: AnalyticsVisualization | null;
}

