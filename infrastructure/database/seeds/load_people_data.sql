-- CAP Enterprise: transactional loader for the v1 synthetic People Analytics schema.
-- Filenames are fixed and expected to have been copied into /tmp by load_people_data.py.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL lock_timeout = '15s';

CREATE TEMP TABLE stg_departments (
    department_code text, department_name text, active boolean
) ON COMMIT DROP;
CREATE TEMP TABLE stg_job_roles (
    role_code text, role_name text, job_level smallint
) ON COMMIT DROP;
CREATE TEMP TABLE stg_employees (
    employee_code text, full_name text, hire_date date, termination_date date
) ON COMMIT DROP;
CREATE TEMP TABLE stg_assignments (
    employee_code text, department_code text, role_code text, valid_from date, valid_to date
) ON COMMIT DROP;
CREATE TEMP TABLE stg_compensation (
    employee_code text, monthly_salary numeric(12,2), currency_code char(3), valid_from date, valid_to date
) ON COMMIT DROP;

COPY stg_departments FROM '/tmp/cap_seed_departments.csv' WITH (FORMAT csv, HEADER true);
COPY stg_job_roles FROM '/tmp/cap_seed_job_roles.csv' WITH (FORMAT csv, HEADER true);
COPY stg_employees FROM '/tmp/cap_seed_employees.csv' WITH (FORMAT csv, HEADER true);
COPY stg_assignments FROM '/tmp/cap_seed_employee_assignments.csv' WITH (FORMAT csv, HEADER true);
COPY stg_compensation FROM '/tmp/cap_seed_compensation_history.csv' WITH (FORMAT csv, HEADER true);

-- Prevent orphans before any inserts; fail and rollback if source is inconsistent.
DO $$ BEGIN
    IF EXISTS (
        SELECT 1 FROM stg_assignments a
        LEFT JOIN stg_employees e USING (employee_code)
        LEFT JOIN stg_departments d USING (department_code)
        LEFT JOIN stg_job_roles r USING (role_code)
        WHERE e.employee_code IS NULL OR d.department_code IS NULL OR r.role_code IS NULL
    ) OR EXISTS (
        SELECT 1 FROM stg_compensation c LEFT JOIN stg_employees e USING (employee_code)
        WHERE e.employee_code IS NULL
    ) THEN
        RAISE EXCEPTION 'Staging references unknown employees, departments or roles';
    END IF;
    IF EXISTS (SELECT 1 FROM stg_departments GROUP BY department_code HAVING count(*) > 1)
       OR EXISTS (SELECT 1 FROM stg_job_roles GROUP BY role_code HAVING count(*) > 1)
       OR EXISTS (SELECT 1 FROM stg_employees GROUP BY employee_code HAVING count(*) > 1)
       OR EXISTS (SELECT 1 FROM stg_assignments GROUP BY employee_code, valid_from HAVING count(*) > 1)
       OR EXISTS (SELECT 1 FROM stg_compensation GROUP BY employee_code, valid_from HAVING count(*) > 1)
    THEN
        RAISE EXCEPTION 'Duplicate business key in staging';
    END IF;
END $$;

INSERT INTO core.departments (department_code, department_name, active)
SELECT department_code, department_name, active FROM stg_departments
ON CONFLICT (department_code) DO UPDATE
SET department_name = EXCLUDED.department_name, active = EXCLUDED.active;

INSERT INTO core.job_roles (role_code, role_name, job_level)
SELECT role_code, role_name, job_level FROM stg_job_roles
ON CONFLICT (role_code) DO UPDATE
SET role_name = EXCLUDED.role_name, job_level = EXCLUDED.job_level;

INSERT INTO core.employees (employee_code, full_name, hire_date, termination_date)
SELECT employee_code, full_name, hire_date, termination_date FROM stg_employees
ON CONFLICT (employee_code) DO UPDATE
SET full_name = EXCLUDED.full_name, hire_date = EXCLUDED.hire_date,
    termination_date = EXCLUDED.termination_date;

INSERT INTO core.employee_assignments (employee_id, department_id, job_role_id, valid_from, valid_to)
SELECT e.employee_id, d.department_id, r.job_role_id, a.valid_from, a.valid_to
FROM stg_assignments a
JOIN core.employees e USING (employee_code)
JOIN core.departments d USING (department_code)
JOIN core.job_roles r ON r.role_code = a.role_code
ON CONFLICT (employee_id, valid_from) DO UPDATE
SET department_id = EXCLUDED.department_id,
    job_role_id = EXCLUDED.job_role_id,
    valid_to = EXCLUDED.valid_to;

INSERT INTO core.compensation_history (employee_id, monthly_salary, currency_code, valid_from, valid_to)
SELECT e.employee_id, c.monthly_salary, c.currency_code, c.valid_from, c.valid_to
FROM stg_compensation c
JOIN core.employees e USING (employee_code)
ON CONFLICT (employee_id, valid_from) DO UPDATE
SET monthly_salary = EXCLUDED.monthly_salary,
    currency_code = EXCLUDED.currency_code, valid_to = EXCLUDED.valid_to;

-- Keep source records for synthetic provenance; fixed batch name for reproducible reruns.
INSERT INTO raw.people_records (source_batch, source_key, payload)
SELECT 'cap-people-v1-seed42', e.employee_code,
       jsonb_build_object('employee_code', e.employee_code,
                          'full_name', e.full_name,
                          'hire_date', e.hire_date,
                          'termination_date', e.termination_date)
FROM stg_employees e
ON CONFLICT (source_batch, source_key) DO UPDATE
SET payload = EXCLUDED.payload;

-- A post-load consistency check; a failure aborts the complete transaction.
DO $$ BEGIN
 IF (SELECT count(*) FROM core.employees WHERE employee_code LIKE 'EMP%') < (SELECT count(*) FROM stg_employees)
    OR (SELECT count(*) FROM raw.people_records WHERE source_batch = 'cap-people-v1-seed42') < (SELECT count(*) FROM stg_employees)
 THEN RAISE EXCEPTION 'Post-load employee/source counts are incomplete';
 END IF;
END $$;
COMMIT;

SELECT 'core.departments' AS table_name, count(*) AS rows FROM core.departments
UNION ALL SELECT 'core.job_roles', count(*) FROM core.job_roles
UNION ALL SELECT 'core.employees', count(*) FROM core.employees
UNION ALL SELECT 'core.employee_assignments', count(*) FROM core.employee_assignments
UNION ALL SELECT 'core.compensation_history', count(*) FROM core.compensation_history
UNION ALL SELECT 'raw.people_records', count(*) FROM raw.people_records
ORDER BY 1;
