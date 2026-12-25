export interface HeadcountDepartment {
  department_code: string;
  department_name: string;
  headcount: number;
}

export interface AnalyticsVisualization {
  type: string;
  x: string;
  y: string;
}

export interface AnalyticsResponse {
  answer: string;
  metric: string | null;
  period: string | null;
  source: string | null;
  data: HeadcountDepartment[];
  visualization: AnalyticsVisualization | null;
}