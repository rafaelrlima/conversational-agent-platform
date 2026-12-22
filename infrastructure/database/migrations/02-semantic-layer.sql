-- CAP Enterprise | MVP 2 Phase 4 | Semantic Layer v1
-- PostgreSQL 17; requires Phase 1 tables and Phase 3 synthetic loader.
-- Data reporting window: 2024-11-01 through 2026-10-31 (24 complete months).
-- All reporting dates use the employee's termination_date inclusively;
-- assignment/compensation valid_to is EXCLUSIVE.
BEGIN;

CREATE SCHEMA IF NOT EXISTS analytics;

CREATE TABLE IF NOT EXISTS analytics.metric_catalog (
    metric_code text PRIMARY KEY,
    metric_name text NOT NULL,
    definition text NOT NULL,
    formula text NOT NULL,
    grain text NOT NULL,
    unit text NOT NULL,
    source_view text NOT NULL,
    limitations text NOT NULL
);

-- One row per month and department, even when a department has zero staff.
CREATE OR REPLACE VIEW analytics.vw_headcount AS
WITH calendar AS (
    SELECT month_start::date AS month_start,
           ((month_start + interval '1 month')::date - 1) AS month_end
    FROM generate_series(timestamp '2024-11-01', timestamp '2026-10-01', interval '1 month') AS s(month_start)
)
SELECT c.month_start, c.month_end, d.department_id, d.department_code,
       d.department_name,
       count(DISTINCT e.employee_id)::bigint AS headcount
FROM calendar c
CROSS JOIN core.departments d
LEFT JOIN core.employee_assignments a
  ON a.department_id = d.department_id
 AND a.valid_from <= c.month_end
 AND (a.valid_to IS NULL OR a.valid_to > c.month_end)
LEFT JOIN core.employees e
  ON e.employee_id = a.employee_id
 AND e.hire_date <= c.month_end
 AND (e.termination_date IS NULL OR e.termination_date >= c.month_end)
GROUP BY c.month_start, c.month_end, d.department_id, d.department_code, d.department_name;

-- Turnover denominator = arithmetic mean of staff at the previous month-end
-- and staff at the current month-end. Zero denominator yields NULL, not zero.
-- Departures are attributed to the department effective on the termination date.
CREATE OR REPLACE VIEW analytics.vw_turnover AS
WITH opening_headcount AS (
    SELECT h.month_start, h.department_id,
           count(DISTINCT e.employee_id)::bigint AS opening_headcount
    FROM analytics.vw_headcount h
    LEFT JOIN core.employee_assignments a
      ON a.department_id = h.department_id
     AND a.valid_from <= (h.month_start - 1)
     AND (a.valid_to IS NULL OR a.valid_to > (h.month_start - 1))
    LEFT JOIN core.employees e
      ON e.employee_id = a.employee_id
     AND e.hire_date <= (h.month_start - 1)
     AND (e.termination_date IS NULL OR e.termination_date >= (h.month_start - 1))
    GROUP BY h.month_start, h.department_id
), departures AS (
    SELECT h.month_start, h.department_id,
           count(DISTINCT e.employee_id)::bigint AS terminations
    FROM analytics.vw_headcount h
    LEFT JOIN core.employee_assignments a
      ON a.department_id = h.department_id
    LEFT JOIN core.employees e
      ON e.employee_id = a.employee_id
     AND e.termination_date >= h.month_start
     AND e.termination_date <= h.month_end
     AND a.valid_from <= e.termination_date
     AND (a.valid_to IS NULL OR a.valid_to > e.termination_date)
    GROUP BY h.month_start, h.department_id
)
SELECT h.month_start, h.month_end, h.department_id, h.department_code,
       h.department_name, o.opening_headcount,
       h.headcount AS closing_headcount, d.terminations,
       round((o.opening_headcount + h.headcount)::numeric / 2, 2) AS average_headcount,
       round(100.0 * d.terminations /
             nullif((o.opening_headcount + h.headcount)::numeric / 2, 0), 2) AS turnover_pct
FROM analytics.vw_headcount h
JOIN opening_headcount o USING (month_start, department_id)
JOIN departures d USING (month_start, department_id);

-- Monthly base salary run rate, NOT actual payroll paid or employer cost.
-- Only active employees with a valid assignment and BRL compensation row
-- effective on month-end are included; no currency conversion takes place.
CREATE OR REPLACE VIEW analytics.vw_salary_analysis AS
SELECT h.month_start, h.month_end, h.department_id, h.department_code,
       h.department_name,
       count(DISTINCT c.employee_id)::bigint AS employees_with_salary,
       coalesce(sum(c.monthly_salary), 0)::numeric(18,2) AS monthly_salary_run_rate_brl,
       round(avg(c.monthly_salary), 2)::numeric(18,2) AS average_monthly_salary_brl
FROM analytics.vw_headcount h
LEFT JOIN core.employee_assignments a
  ON a.department_id = h.department_id
 AND a.valid_from <= h.month_end
 AND (a.valid_to IS NULL OR a.valid_to > h.month_end)
LEFT JOIN core.employees e
  ON e.employee_id = a.employee_id
 AND e.hire_date <= h.month_end
 AND (e.termination_date IS NULL OR e.termination_date >= h.month_end)
LEFT JOIN core.compensation_history c
  ON c.employee_id = e.employee_id
 AND c.currency_code = 'BRL'
 AND c.valid_from <= h.month_end
 AND (c.valid_to IS NULL OR c.valid_to > h.month_end)
GROUP BY h.month_start, h.month_end, h.department_id, h.department_code, h.department_name;

CREATE OR REPLACE VIEW analytics.vw_department_metrics AS
SELECT h.month_start, h.month_end, h.department_id, h.department_code,
       h.department_name, h.headcount,
       t.opening_headcount, t.terminations, t.average_headcount, t.turnover_pct,
       s.employees_with_salary, s.monthly_salary_run_rate_brl,
       s.average_monthly_salary_brl
FROM analytics.vw_headcount h
JOIN analytics.vw_turnover t USING (month_start, department_id)
JOIN analytics.vw_salary_analysis s USING (month_start, department_id);

INSERT INTO analytics.metric_catalog
  (metric_code, metric_name, definition, formula, grain, unit, source_view, limitations)
VALUES
 ('headcount', 'Headcount at month end',
  'Distinct active employees assigned to the department at the calendar month end.',
  'COUNT(DISTINCT employee_id) where hire_date <= month_end, termination_date IS NULL OR >= month_end, and assignment active at month_end.',
  'month, department', 'employees', 'analytics.vw_headcount',
  'Inclusive termination date; exclusive assignment valid_to. Snapshot only, not a daily average.'),
 ('terminations', 'Terminations during month',
  'Employees with termination_date during the calendar month, attributed to the department effective on that date.',
  'COUNT(DISTINCT employee_id) where termination_date BETWEEN month_start AND month_end and assignment effective at termination.',
  'month, department', 'employees', 'analytics.vw_turnover',
  'Assumes one employment spell per employee. Not equivalent to regretted attrition.'),
 ('turnover_pct', 'Monthly turnover rate',
  'Monthly terminations divided by the average of opening and closing headcount, expressed as percent.',
  '100 * terminations / NULLIF((opening_headcount + closing_headcount) / 2, 0)',
  'month, department', 'percent', 'analytics.vw_turnover',
  'Definition is project-specific. NULL when average headcount is zero. Company-wide rate must be recalculated from summed components, not averaged across departments.'),
 ('monthly_salary_run_rate_brl', 'Monthly base salary run rate',
  'Sum of valid monthly base salaries for active assigned employees at month end.',
  'SUM(monthly_salary) for BRL compensation records effective on month_end and active assigned employees.',
  'month, department', 'BRL/month', 'analytics.vw_salary_analysis',
  'Not payroll paid, benefits, payroll taxes, or fully-loaded employer cost. No FX conversion.'),
 ('average_monthly_salary_brl', 'Average monthly base salary',
  'Average of valid BRL monthly base salary records for active assigned employees at month end.',
  'AVG(monthly_salary) for BRL compensation records effective on month_end and active assigned employees.',
  'month, department', 'BRL/month/employee', 'analytics.vw_salary_analysis',
  'NULL if no eligible salary records. Excludes missing or non-BRL compensation.')
ON CONFLICT (metric_code) DO UPDATE
SET metric_name = EXCLUDED.metric_name,
    definition = EXCLUDED.definition,
    formula = EXCLUDED.formula,
    grain = EXCLUDED.grain,
    unit = EXCLUDED.unit,
    source_view = EXCLUDED.source_view,
    limitations = EXCLUDED.limitations;

COMMENT ON VIEW analytics.vw_headcount IS 'Monthly department-level active employee snapshot; synthetic CAP Enterprise data.';
COMMENT ON VIEW analytics.vw_turnover IS 'Monthly department turnover with explicit denominator; NULL for undefined rates.';
COMMENT ON VIEW analytics.vw_salary_analysis IS 'Monthly contracted salary run rate in BRL, not realized payroll.';
COMMENT ON VIEW analytics.vw_department_metrics IS 'Combined monthly department metrics; use source metric definitions.';
COMMENT ON TABLE analytics.metric_catalog IS 'Human-readable, version 1 synthetic analytical metric definitions.';
COMMIT;
