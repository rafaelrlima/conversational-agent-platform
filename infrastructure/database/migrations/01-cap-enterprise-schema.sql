-- CAP Enterprise | MVP 2 | Phase 1 | Synthetic People Analytics schema
-- PostgreSQL 17. No data inserted; no roles created in this phase.
BEGIN;

CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS core;
CREATE SCHEMA IF NOT EXISTS analytics;

-- Synthetic source record landing area (populated in Phase 2).
CREATE TABLE IF NOT EXISTS raw.people_records (
    record_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    source_batch text NOT NULL,
    source_key text NOT NULL,
    payload jsonb NOT NULL,
    loaded_at timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT uq_people_source UNIQUE (source_batch, source_key),
    CONSTRAINT ck_people_payload_object CHECK (jsonb_typeof(payload) = 'object')
);

CREATE TABLE IF NOT EXISTS core.departments (
    department_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    department_code varchar(20) NOT NULL UNIQUE,
    department_name varchar(120) NOT NULL UNIQUE,
    active boolean NOT NULL DEFAULT true
);

CREATE TABLE IF NOT EXISTS core.job_roles (
    job_role_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    role_code varchar(20) NOT NULL UNIQUE,
    role_name varchar(120) NOT NULL,
    job_level smallint NOT NULL CHECK (job_level BETWEEN 1 AND 10)
);

-- Employees are fictional. A first version models one employment spell per employee.
CREATE TABLE IF NOT EXISTS core.employees (
    employee_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    employee_code varchar(24) NOT NULL UNIQUE,
    full_name varchar(180) NOT NULL,
    hire_date date NOT NULL,
    termination_date date,
    CONSTRAINT ck_employment_dates CHECK (
        termination_date IS NULL OR termination_date >= hire_date
    )
);

-- A department/job assignment effective over an inclusive start and exclusive end date.
-- An employee may move between departments without losing history.
CREATE TABLE IF NOT EXISTS core.employee_assignments (
    assignment_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    employee_id bigint NOT NULL REFERENCES core.employees(employee_id),
    department_id bigint NOT NULL REFERENCES core.departments(department_id),
    job_role_id bigint NOT NULL REFERENCES core.job_roles(job_role_id),
    valid_from date NOT NULL,
    valid_to date,
    CONSTRAINT ck_assignment_dates CHECK (valid_to IS NULL OR valid_to > valid_from),
    CONSTRAINT uq_assignment_start UNIQUE (employee_id, valid_from)
);

-- Historical salary amounts; currency is explicitly captured rather than assumed.
CREATE TABLE IF NOT EXISTS core.compensation_history (
    compensation_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    employee_id bigint NOT NULL REFERENCES core.employees(employee_id),
    monthly_salary numeric(12,2) NOT NULL CHECK (monthly_salary > 0),
    currency_code char(3) NOT NULL DEFAULT 'BRL',
    valid_from date NOT NULL,
    valid_to date,
    CONSTRAINT ck_compensation_dates CHECK (valid_to IS NULL OR valid_to > valid_from),
    CONSTRAINT uq_compensation_start UNIQUE (employee_id, valid_from)
);

CREATE INDEX IF NOT EXISTS idx_assignments_employee_dates
    ON core.employee_assignments(employee_id, valid_from, valid_to);
CREATE INDEX IF NOT EXISTS idx_assignments_department
    ON core.employee_assignments(department_id);
CREATE INDEX IF NOT EXISTS idx_compensation_employee_dates
    ON core.compensation_history(employee_id, valid_from, valid_to);
CREATE INDEX IF NOT EXISTS idx_employees_hire_termination
    ON core.employees(hire_date, termination_date);

COMMENT ON SCHEMA raw IS 'Unmodified synthetic source records for traceability.';
COMMENT ON SCHEMA core IS 'Validated relational synthetic enterprise data.';
COMMENT ON SCHEMA analytics IS 'Approved analytics views and semantic metrics; populated in a later phase.';
COMMENT ON TABLE core.employee_assignments IS 'Non-overlapping assignment periods must be enforced by the loader/validation in Phase 2; end dates are exclusive.';
COMMENT ON TABLE core.compensation_history IS 'Non-overlapping compensation periods must be enforced by the loader/validation in Phase 2; end dates are exclusive.';

COMMIT;
