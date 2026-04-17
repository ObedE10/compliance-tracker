import pandas as pd
import os

os.makedirs('outputs', exist_ok=True)

df = pd.read_csv('data/processed_requests.csv')

writer = pd.ExcelWriter('outputs/exemption_tracker.xlsx', engine='openpyxl')

# Sheet 1 - All requests
df.to_excel(writer, sheet_name='All Requests', index=False)

# Sheet 2 - Overdue only
overdue = df[df['overdue'] == 1]
overdue.to_excel(writer, sheet_name='Overdue - Action Required', index=False)

# Sheet 3 - High priority open
high_open = df[(df['priority'] == 'High') & (df['status'].isin(['Pending', 'Under Review', 'Escalated']))]
high_open.to_excel(writer, sheet_name='High Priority Open', index=False)

# Sheet 4 - Weekly KPI summary
summary = pd.DataFrame({
    'Metric': [
        'Total Requests',
        'Overdue',
        'Pending / In Review',
        'Approved',
        'Rejected',
        'Escalated',
        'High Priority Open',
        'Avg Days Open (Active)'
    ],
    'Value': [
        len(df),
        df['overdue'].sum(),
        df[df['status'].isin(['Pending', 'Under Review'])].shape[0],
        df[df['status'] == 'Approved'].shape[0],
        df[df['status'] == 'Rejected'].shape[0],
        df[df['status'] == 'Escalated'].shape[0],
        len(high_open),
        round(df[df['status'].isin(['Pending', 'Under Review', 'Escalated'])]['days_open'].mean(), 1)
    ]
})
summary.to_excel(writer, sheet_name='Weekly KPI Summary', index=False)

writer.close()
print("Excel workbook saved: outputs/exemption_tracker.xlsx")
print(f"Sheets: All Requests, Overdue, High Priority Open, Weekly KPI Summary")
