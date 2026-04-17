import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs('outputs', exist_ok=True)

df = pd.read_csv('data/exemption_requests.csv', parse_dates=['submission_date', 'deadline', 'resolution_date'])

# ── Status classification logic ────────────────────────────────────────────────
def classify_status(row):
    if row['status'] == 'Approved':
        return 'Resolved - Approved'
    elif row['status'] == 'Rejected':
        return 'Resolved - Rejected'
    elif row['overdue'] == 1:
        return 'OVERDUE - Action Required'
    elif row['status'] == 'Escalated':
        return 'Escalated - Senior Review'
    elif row['status'] == 'Under Review':
        return 'In Progress'
    else:
        return 'Awaiting Review'

df['status_label'] = df.apply(classify_status, axis=1)

# ── Weekly summary report ──────────────────────────────────────────────────────
print("=" * 60)
print("WEEKLY EXEMPTION REQUEST SUMMARY REPORT")
print("Reference Date: 2025-04-01")
print("=" * 60)

total = len(df)
overdue = df['overdue'].sum()
pending = df[df['status'].isin(['Pending', 'Under Review', 'Escalated'])].shape[0]
approved = df[df['status'] == 'Approved'].shape[0]
rejected = df[df['status'] == 'Rejected'].shape[0]

print(f"\nTotal requests:      {total}")
print(f"Overdue:             {overdue}  ({'*ACTION REQUIRED*' if overdue > 0 else 'None'})")
print(f"Pending/In progress: {pending}")
print(f"Approved:            {approved}")
print(f"Rejected:            {rejected}")

print("\n--- OVERDUE REQUESTS ---")
overdue_df = df[df['overdue'] == 1][['client_name', 'exemption_type', 'deadline', 'vetting_team', 'priority']]
if len(overdue_df) > 0:
    print(overdue_df.to_string(index=False))
else:
    print("None")

print("\n--- HIGH PRIORITY OPEN REQUESTS ---")
high_priority = df[(df['priority'] == 'High') & (df['status'].isin(['Pending', 'Under Review', 'Escalated']))]
print(high_priority[['client_name', 'exemption_type', 'status', 'days_open', 'vetting_team']].to_string(index=False))

# ── Save processed data ────────────────────────────────────────────────────────
df.to_csv('data/processed_requests.csv', index=False)

# ── Charts ─────────────────────────────────────────────────────────────────────

# Status breakdown
fig, ax = plt.subplots(figsize=(8, 5))
status_counts = df['status'].value_counts()
colors = {'Approved': '#2ecc71', 'Rejected': '#e74c3c', 'Under Review': '#3498db',
          'Pending': '#f39c12', 'Escalated': '#9b59b6'}
bars = ax.bar(status_counts.index, status_counts.values,
              color=[colors.get(s, 'steelblue') for s in status_counts.index])
ax.set_title('Exemption Requests by Status', fontsize=14, fontweight='bold')
ax.set_xlabel('Status')
ax.set_ylabel('Number of Requests')
for bar, val in zip(bars, status_counts.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            str(val), ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/status_breakdown.png', dpi=150)
plt.close()

# Requests by vetting team
fig, ax = plt.subplots(figsize=(8, 5))
team_counts = df['vetting_team'].value_counts()
team_counts.plot(kind='bar', color='steelblue', ax=ax)
ax.set_title('Requests by Vetting Team', fontsize=14, fontweight='bold')
ax.set_xlabel('Vetting Team')
ax.set_ylabel('Number of Requests')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('outputs/requests_by_team.png', dpi=150)
plt.close()

# Exemption type breakdown
fig, ax = plt.subplots(figsize=(9, 5))
type_counts = df['exemption_type'].value_counts()
type_counts.plot(kind='barh', color='darkcyan', ax=ax)
ax.set_title('Requests by Exemption Type', fontsize=14, fontweight='bold')
ax.set_xlabel('Number of Requests')
plt.tight_layout()
plt.savefig('outputs/exemption_types.png', dpi=150)
plt.close()

# Days open distribution
fig, ax = plt.subplots(figsize=(8, 5))
open_requests = df[df['status'].isin(['Pending', 'Under Review', 'Escalated'])]
open_requests['days_open'].hist(bins=20, color='steelblue', edgecolor='white', ax=ax)
ax.set_title('Days Open — Active Requests', fontsize=14, fontweight='bold')
ax.set_xlabel('Days Open')
ax.set_ylabel('Number of Requests')
plt.tight_layout()
plt.savefig('outputs/days_open_distribution.png', dpi=150)
plt.close()

# Priority vs overdue heatmap
pivot = df.groupby(['priority', 'overdue']).size().unstack(fill_value=0)
pivot.columns = ['On Track', 'Overdue']
fig, ax = plt.subplots(figsize=(6, 4))
sns.heatmap(pivot, annot=True, fmt='d', cmap='YlOrRd', ax=ax, linewidths=0.5)
ax.set_title('Overdue Requests by Priority', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/priority_overdue_heatmap.png', dpi=150)
plt.close()

print("\nAll outputs saved to outputs/")
