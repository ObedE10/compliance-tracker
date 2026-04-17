import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

NUM_CLIENTS = 50

client_ids = [f'CLT{str(i).zfill(3)}' for i in range(1, NUM_CLIENTS + 1)]

client_names = [
    'Apex Capital Ltd', 'Meridian Asset Management', 'Crestwood Partners',
    'Vantage Equity Group', 'Orion Financial Services', 'Thornbridge Investments',
    'Atlas Wealth Management', 'Pinnacle Fund Services', 'Sterling Bridge Capital',
    'Nexus Securities', 'Harbour Point Advisors', 'Solaris Investment Group',
    'Redwood Asset Partners', 'Monarch Capital Solutions', 'Zenith Portfolio Management',
    'Bridgewater Advisory', 'Castleton Fund Group', 'Riverstone Asset Management',
    'Cedarwood Capital', 'Summit Financial Partners', 'Lighthouse Investment Co',
    'Hawkfield Securities', 'Greystone Advisory Group', 'Clifton Wealth Partners',
    'Ashford Capital Management', 'Pemberton Fund Solutions', 'Kingsway Investments',
    'Westgate Asset Partners', 'Northbrook Capital', 'Eastfield Investment Group',
    'Southgate Securities', 'Lakewood Fund Management', 'Hillcrest Advisory',
    'Oakwood Capital Partners', 'Fernwood Investment Services', 'Brookfield Asset Group',
    'Chadwick Financial', 'Dunmore Capital', 'Fairfield Securities',
    'Greenfield Advisory', 'Hartwell Investments', 'Ironside Capital',
    'Juniper Asset Management', 'Kestrel Investment Partners', 'Langford Capital',
    'Moorfield Fund Services', 'Norwood Securities', 'Overstone Advisory',
    'Parkside Investments', 'Queensgate Capital'
]

exemption_types = [
    'KYC Documentation Waiver',
    'CKO Certification Exemption',
    'AML Enhanced Due Diligence Waiver',
    'Onboarding Deadline Extension',
    'Periodic Review Exemption'
]

vetting_teams = ['Compliance Desk A', 'Compliance Desk B', 'Risk & Controls', 'Legal Review']
statuses = ['Pending', 'Under Review', 'Approved', 'Rejected', 'Escalated']
priorities = ['High', 'Medium', 'Low']

def random_date(start, end):
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))

ref_date = datetime(2025, 4, 1)
rows = []

for i, cid in enumerate(client_ids):
    submission_date = random_date(datetime(2024, 10, 1), datetime(2025, 3, 15))
    deadline = submission_date + timedelta(days=random.choice([30, 45, 60, 90]))
    exemption_type = random.choice(exemption_types)
    vetting_team = random.choice(vetting_teams)
    status = random.choices(statuses, weights=[25, 30, 25, 10, 10])[0]
    priority = random.choice(priorities)

    if status in ['Approved', 'Rejected']:
        resolution_date = submission_date + timedelta(days=random.randint(5, 40))
    else:
        resolution_date = None

    days_open = (ref_date - submission_date).days if resolution_date is None else (resolution_date - submission_date).days
    overdue = 1 if (resolution_date is None and ref_date > deadline) else 0

    rows.append({
        'client_id': cid,
        'client_name': client_names[i],
        'exemption_type': exemption_type,
        'submission_date': submission_date.strftime('%Y-%m-%d'),
        'deadline': deadline.strftime('%Y-%m-%d'),
        'vetting_team': vetting_team,
        'status': status,
        'priority': priority,
        'resolution_date': resolution_date.strftime('%Y-%m-%d') if resolution_date else None,
        'days_open': days_open,
        'overdue': overdue
    })

df = pd.DataFrame(rows)
df.to_csv('data/exemption_requests.csv', index=False)
print(f"Generated {len(df)} exemption requests")
print(f"Overdue: {df['overdue'].sum()}")
print(df.head())
