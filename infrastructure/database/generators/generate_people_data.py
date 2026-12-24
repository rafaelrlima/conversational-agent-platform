"""CAP Enterprise: deterministic, fictional People Analytics CSV generator.

No third-party dependencies. Run: python generate_people_data.py --output-dir seeds
"""
import argparse
import csv
import hashlib
import json
import random
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

SEED_DEFAULT = 42
AS_OF = date(2026, 10, 31)  # Fixed end for reproducible 24-month series.
WINDOW_START = date(2024, 11, 1)
DEPARTMENT_NAMES = [
    'Finance', 'Human Resources', 'Technology', 'Operations', 'Sales',
    'Marketing', 'Customer Experience', 'Risk', 'Compliance', 'Legal',
    'Data Analytics', 'Product'
]
FIRST = ['Ana','Bruno','Carla','Daniel','Elisa','Felipe','Gabriela','Henrique','Isabela','Joao','Larissa','Marcos','Natalia','Paulo','Renata','Tiago','Vitoria','Yasmin','Aline','Roberto']
LAST = ['Silva','Costa','Oliveira','Santos','Lima','Almeida','Rocha','Souza','Mendes','Ribeiro','Fernandes','Pereira','Gomes','Martins','Barros']


def write_csv(folder, filename, columns, rows):
    path = folder / filename
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    return path


def strdate(value):
    return value.isoformat() if value else ''


def first_day_next_month(value):
    return date(value.year + 1, 1, 1) if value.month == 12 else date(value.year, value.month + 1, 1)


def generate(output_dir, seed, employee_count):
    rng = random.Random(seed)
    output_dir.mkdir(parents=True, exist_ok=True)
    departments = [dict(department_code=f'DEP{i:02d}', department_name=name, active='true')
                   for i, name in enumerate(DEPARTMENT_NAMES, 1)]
    roles = [dict(role_code=f'ROLE{i * 5 + level:02d}', role_name=f'{specialty} Level {level}', job_level=level)
             for i, specialty in enumerate(['Analyst','Specialist','Engineer','Coordinator','Manager','Consultant','Architect','Director'], 0)
             for level in range(1, 6)]
    assert len(roles) == 40
    assert len({r['role_code'] for r in roles}) == 40
    assert len({d['department_code'] for d in departments}) == len(departments)
    employees, assignments, compensation = [], [], []
    for i in range(1, employee_count + 1):
        code = f'EMP{i:05d}'
        hire = date(2020, 1, 1) + timedelta(days=rng.randint(0, (AS_OF - date(2020, 1, 1)).days))
        duration = (AS_OF - hire).days
        terminated = (hire + timedelta(days=rng.randint(60, duration))
                      if duration >= 60 and rng.random() < 0.17 else None)
        last_active = terminated or AS_OF
        user = dict(employee_code=code, full_name=f'{rng.choice(FIRST)} {rng.choice(LAST)} {i:04d}',
                    hire_date=strdate(hire), termination_date=strdate(terminated))
        employees.append(user)
        dept1 = rng.choice(departments)['department_code']
        role1 = rng.choice(roles)['role_code']
        # At most one transfer, only if there is room on each side.
        transfer_span = (last_active - hire).days
        transfer = hire + timedelta(days=rng.randint(90, transfer_span - 30)) if transfer_span >= 150 and rng.random() < 0.22 else None
        exclusive_end = terminated + timedelta(days=1) if terminated else None
        assignments.append(dict(employee_code=code, department_code=dept1, role_code=role1,
                                valid_from=strdate(hire), valid_to=strdate(transfer or exclusive_end)))
        if transfer:
            dept2 = rng.choice([d['department_code'] for d in departments if d['department_code'] != dept1])
            assignments.append(dict(employee_code=code, department_code=dept2, role_code=rng.choice(roles)['role_code'],
                                    valid_from=strdate(transfer), valid_to=strdate(exclusive_end)))
        # Salary periods cover employment within the fixed 24-month window.
        cursor = max(hire, WINDOW_START)
        salary = rng.randint(2700, 19000)
        while cursor <= last_active:
            next_boundary = first_day_next_month(cursor)
            period_end = min(next_boundary, last_active + timedelta(days=1)) if terminated else (next_boundary if next_boundary <= AS_OF else None)
            compensation.append(dict(employee_code=code, monthly_salary=f'{salary:.2f}', currency_code='BRL',
                                     valid_from=strdate(cursor), valid_to=strdate(period_end)))
            if period_end is None or period_end > AS_OF:
                break
            cursor = period_end
            if rng.random() < 0.08:
                salary = round(salary * rng.uniform(1.01, 1.08))
    assert len(employees) == employee_count
    assert len({e['employee_code'] for e in employees}) == employee_count
    # Ensure every employee's assignment spans the employed interval, without gaps/overlaps.
    by_person = {}
    for row in assignments:
        by_person.setdefault(row['employee_code'], []).append(row)
    for employee in employees:
        periods = by_person[employee['employee_code']]
        assert periods[0]['valid_from'] == employee['hire_date']
        for a, b in zip(periods, periods[1:]):
            assert a['valid_to'] == b['valid_from']
        term = employee['termination_date']
        assert periods[-1]['valid_to'] == (strdate(date.fromisoformat(term) + timedelta(days=1)) if term else '')
    for seq in (assignments, compensation):
        seen = Counter((row['employee_code'], row['valid_from']) for row in seq)
        assert max(seen.values(), default=0) == 1
        for row in seq:
            assert not row['valid_to'] or row['valid_to'] > row['valid_from']
    specs = [
        ('departments.csv', ['department_code','department_name','active'], departments),
        ('job_roles.csv', ['role_code','role_name','job_level'], roles),
        ('employees.csv', ['employee_code','full_name','hire_date','termination_date'], employees),
        ('employee_assignments.csv', ['employee_code','department_code','role_code','valid_from','valid_to'], assignments),
        ('compensation_history.csv', ['employee_code','monthly_salary','currency_code','valid_from','valid_to'], compensation)
    ]
    manifest = {'dataset': 'CAP Enterprise Fictional People Analytics', 'synthetic': True,
                'seed': seed, 'as_of': AS_OF.isoformat(), 'history_window_start': WINDOW_START.isoformat(),
                'employee_count': employee_count, 'tables': {}, 'checksums_sha256': {},
                'note': 'Business codes are join keys for the future loading phase; these CSVs are not direct COPY imports to identity/FK tables.'}
    for filename, fields, rows in specs:
        path = write_csv(output_dir, filename, fields, rows)
        manifest['tables'][filename] = len(rows)
        manifest['checksums_sha256'][filename] = hashlib.sha256(path.read_bytes()).hexdigest()
    (output_dir / 'manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return manifest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=Path('infrastructure/database/seeds/generated'))
    parser.add_argument('--seed', type=int, default=SEED_DEFAULT)
    parser.add_argument('--employees', type=int, default=2000)
    args = parser.parse_args()
    if not 1 <= args.employees <= 100000:
        parser.error('--employees must be between 1 and 100000')
    print(json.dumps(generate(args.output_dir, args.seed, args.employees), indent=2))
