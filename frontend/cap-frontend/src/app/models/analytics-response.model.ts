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

export interface AnalyticsVisualization {
  type: string;
  x: string;
  y: string;
}

export interface AnalyticsResponse {
  answer: string;
  metric: 'headcount' | 'turnover' | null;
  period: string | null;
  source: string | null;
  data: HeadcountDepartment[] | TurnoverDepartment[];
  visualization: AnalyticsVisualization | null;
}