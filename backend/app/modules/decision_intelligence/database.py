"""Read-only analytics database connection, configured via environment."""
import os
import psycopg
from psycopg.rows import dict_row


def connect_analytics():
    password = os.getenv('ANALYTICS_DB_PASSWORD')
    if not password:
        raise RuntimeError('ANALYTICS_DB_PASSWORD is not configured')
    return psycopg.connect(
        host=os.getenv('ANALYTICS_DB_HOST', 'localhost'),
        port=int(os.getenv('ANALYTICS_DB_PORT', '5432')),
        dbname=os.getenv('ANALYTICS_DB_NAME', 'eadip'),
        user=os.getenv('ANALYTICS_DB_USER', 'cap_analytics_app'),
        password=password,
        connect_timeout=5,
        options='-c default_transaction_read_only=on -c statement_timeout=5000',
        row_factory=dict_row,
    )
