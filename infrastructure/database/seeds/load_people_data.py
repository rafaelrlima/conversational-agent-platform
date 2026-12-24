"""CAP Enterprise synthetic People Analytics data loader via Docker PostgreSQL.

This tool never deletes/truncates database tables or volumes. By default,
validates manifests and prompts a dry-run; use --apply to write to the DB.
Requires the Phase 1 schema and Docker container eadip-postgres.
"""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

EXPECTED_HEADERS = {
    'departments.csv': ['department_code','department_name','active'],
    'job_roles.csv': ['role_code','role_name','job_level'],
    'employees.csv': ['employee_code','full_name','hire_date','termination_date'],
    'employee_assignments.csv': ['employee_code','department_code','role_code','valid_from','valid_to'],
    'compensation_history.csv': ['employee_code','monthly_salary','currency_code','valid_from','valid_to']
}
CONTAINER = 'eadip-postgres'


def validate(data_dir):
    manifest_path = data_dir / 'manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    if manifest.get('synthetic') is not True or manifest.get('seed') != 42:
        raise ValueError('This v1 loader supports only the synthetic seed=42 dataset')
    if manifest.get('employee_count') != 2000:
        raise ValueError('This v1 loader expects the 2000-employee dataset')
    for filename, fields in EXPECTED_HEADERS.items():
        path = data_dir / filename
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != manifest['checksums_sha256'][filename]:
            raise ValueError(f'Checksum mismatch: {filename}')
        keys = {
            'departments.csv': ('department_code',),
            'job_roles.csv': ('role_code',),
            'employees.csv': ('employee_code',),
            'employee_assignments.csv': ('employee_code', 'valid_from'),
            'compensation_history.csv': ('employee_code', 'valid_from')
        }[filename]
        with path.open(encoding='utf-8', newline='') as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != fields:
                raise ValueError(f'Unexpected CSV columns: {filename}')
            seen = set()
            count = 0
            for row in reader:
                count += 1
                key = tuple(row[column] for column in keys)
                if key in seen:
                    raise ValueError(f'Duplicate business key in {filename}: {key}')
                seen.add(key)
        if count != manifest['tables'][filename]:
            raise ValueError(f'Row count mismatch: {filename}')
    print('CSV headers, counts and checksums validated successfully.')
    return manifest


def run(args, input_sql=None):
    print('+', ' '.join(args), flush=True)
    proc = subprocess.run(args, text=True, input=input_sql, capture_output=True, encoding='utf-8', errors='replace')
    if proc.returncode:
        if proc.stderr:
            print(proc.stderr, file=sys.stderr)
        raise RuntimeError(f'Command failed with exit code {proc.returncode}')
    if proc.stdout.strip():
        print(proc.stdout.strip())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-dir', type=Path, default=Path('infrastructure/database/seeds/generated'))
    parser.add_argument('--sql-file', type=Path, default=Path('infrastructure/database/seeds/load_people_data.sql'))
    parser.add_argument('--apply', action='store_true', help='Execute the transaction in Docker PostgreSQL')
    options = parser.parse_args()
    data_dir = options.data_dir.resolve()
    report = validate(data_dir)
    print(json.dumps(report['tables'], indent=2))
    if not options.apply:
        print('DRY RUN: no database changes. Pass --apply to import CSVs.')
        return
    sql = options.sql_file.read_text(encoding='utf-8')
    if 'BEGIN;' not in sql or 'COMMIT;' not in sql:
        raise ValueError('SQL transaction markers not found')
    run(['docker', 'exec', CONTAINER, 'pg_isready', '-U', 'eadip_admin', '-d', 'eadip'])
    for filename in EXPECTED_HEADERS:
        destination = f'{CONTAINER}:/tmp/cap_seed_{filename}'
        run(['docker', 'cp', str(data_dir / filename), destination])
    run(['docker', 'exec', '-i', CONTAINER, 'psql', '-X', '-v', 'ON_ERROR_STOP=1',
         '-U', 'eadip_admin', '-d', 'eadip'], input_sql=sql)
    print('CAP Enterprise load finished and row counts printed above.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, RuntimeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        raise SystemExit(1)
