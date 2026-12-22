-- CAP Enterprise | Semantic layer regression checks, expected synthetic seed=42.
-- Run with: psql -v ON_ERROR_STOP=1 -f 03-validate-semantic-layer.sql
\set ON_ERROR_STOP on
DO $$
DECLARE
    expected_rows bigint;
    actual_rows bigint;
BEGIN
    SELECT count(*) * 24 INTO expected_rows FROM core.departments;
    IF expected_rows <> 288 THEN
        RAISE EXCEPTION 'Expected 12 departments x 24 months, found % rows', expected_rows;
    END IF;
    SELECT count(*) INTO actual_rows FROM analytics.vw_headcount;
    IF actual_rows <> expected_rows THEN
        RAISE EXCEPTION 'Headcount view rows %, expected %', actual_rows, expected_rows;
    END IF;
    SELECT count(*) INTO actual_rows FROM analytics.vw_turnover;
    IF actual_rows <> expected_rows THEN
        RAISE EXCEPTION 'Turnover view rows %, expected %', actual_rows, expected_rows;
    END IF;
    SELECT count(*) INTO actual_rows FROM analytics.vw_salary_analysis;
    IF actual_rows <> expected_rows THEN
        RAISE EXCEPTION 'Salary view rows %, expected %', actual_rows, expected_rows;
    END IF;
    SELECT count(*) INTO actual_rows FROM analytics.vw_department_metrics;
    IF actual_rows <> expected_rows THEN
        RAISE EXCEPTION 'Metrics view rows %, expected %', actual_rows, expected_rows;
    END IF;
    IF EXISTS (SELECT 1 FROM analytics.vw_headcount WHERE headcount < 0)
       OR EXISTS (SELECT 1 FROM analytics.vw_turnover WHERE terminations < 0 OR turnover_pct < 0)
       OR EXISTS (SELECT 1 FROM analytics.vw_salary_analysis WHERE monthly_salary_run_rate_brl < 0)
    THEN
        RAISE EXCEPTION 'Negative counts, percentages, or salary totals';
    END IF;
    IF EXISTS (
        SELECT 1 FROM analytics.vw_salary_analysis s
        JOIN analytics.vw_headcount h USING (month_start, department_id)
        WHERE s.employees_with_salary > h.headcount
    ) THEN
        RAISE EXCEPTION 'More paid employees than headcount; inspect overlaps';
    END IF;
    -- A vital assumption: at most one active assignment and salary per employee and date.
    IF EXISTS (
        SELECT 1 FROM core.employee_assignments a
        JOIN core.employee_assignments b
          ON a.employee_id = b.employee_id AND a.assignment_id < b.assignment_id
         AND a.valid_from < coalesce(b.valid_to, 'infinity'::date)
         AND b.valid_from < coalesce(a.valid_to, 'infinity'::date)
    ) THEN
        RAISE EXCEPTION 'Overlapping employee department assignment periods';
    END IF;
    IF EXISTS (
        SELECT 1 FROM core.compensation_history a
        JOIN core.compensation_history b
          ON a.employee_id = b.employee_id AND a.compensation_id < b.compensation_id
         AND a.valid_from < coalesce(b.valid_to, 'infinity'::date)
         AND b.valid_from < coalesce(a.valid_to, 'infinity'::date)
    ) THEN
        RAISE EXCEPTION 'Overlapping salary periods';
    END IF;
    IF (SELECT sum(headcount) FROM analytics.vw_headcount
        WHERE month_start = DATE '2026-10-01') <> 1659 THEN
        RAISE EXCEPTION 'October 2026 headcount differs from validated fixed synthetic fixture (1659)';
    END IF;
    IF (SELECT sum(employees_with_salary) FROM analytics.vw_salary_analysis
        WHERE month_start = DATE '2026-10-01') <> 1659 THEN
        RAISE EXCEPTION 'October 2026 salary coverage differs from fixed synthetic fixture (1659)';
    END IF;
    IF (SELECT count(*) FROM analytics.metric_catalog) < 5 THEN
        RAISE EXCEPTION 'Missing semantic catalog definitions';
    END IF;
    RAISE NOTICE 'PASS: semantic layer structural and data integrity checks';
END $$;

SELECT month_start, sum(headcount) AS company_headcount
FROM analytics.vw_headcount
GROUP BY month_start
ORDER BY month_start DESC
LIMIT 3;

SELECT department_name, headcount, terminations, turnover_pct,
       monthly_salary_run_rate_brl
FROM analytics.vw_department_metrics
WHERE month_start = DATE '2026-10-01'
ORDER BY headcount DESC;
