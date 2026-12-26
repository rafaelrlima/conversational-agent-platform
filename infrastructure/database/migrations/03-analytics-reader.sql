-- ==========================================
-- CAP Enterprise
-- Analytics Read-Only Database Role
-- ==========================================

-- Create a role without login credentials.
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM pg_roles
        WHERE rolname = 'cap_analytics_reader'
    ) THEN
        CREATE ROLE cap_analytics_reader
            NOLOGIN
            NOSUPERUSER
            NOCREATEDB
            NOCREATEROLE
            NOREPLICATION;
    END IF;
END
$$;

-- Restrict schema access.
REVOKE ALL ON SCHEMA raw
FROM cap_analytics_reader;

REVOKE ALL ON SCHEMA core
FROM cap_analytics_reader;

GRANT USAGE ON SCHEMA analytics
TO cap_analytics_reader;

-- Grant read-only access to approved objects.
GRANT SELECT ON
    analytics.vw_headcount,
    analytics.vw_turnover,
    analytics.vw_salary_analysis,
    analytics.vw_department_metrics,
    analytics.metric_catalog
TO cap_analytics_reader;