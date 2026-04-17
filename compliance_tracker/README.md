# Client Exemption & Compliance Tracker

A Python and Excel tool that simulates a client exemption management workflow — tracking request status, vetting stages, approval outcomes and certification deadlines across 50 simulated client accounts.

Built as a personal project to develop skills in compliance data management, business reporting and process automation, directly applicable to CRM, compliance and operations roles in financial services.

---

## Project Structure

```
compliance-tracker/
├── data/
│   ├── exemption_requests.csv      # Generated synthetic requests
│   └── processed_requests.csv     # Classified and enriched data
├── outputs/
│   ├── exemption_tracker.xlsx      # Multi-sheet Excel workbook
│   ├── status_breakdown.png
│   ├── requests_by_team.png
│   ├── exemption_types.png
│   ├── days_open_distribution.png
│   └── priority_overdue_heatmap.png
├── generate_data.py                # Synthetic data generation
├── analyse.py                      # Status classification + reporting + charts
├── generate_excel.py               # Excel workbook generation
├── requirements.txt
└── README.md
```

---

## What It Does

### 1. Data Generation
Creates 50 realistic client exemption requests including:
- Client names and IDs
- Exemption types (KYC waivers, CKO certification, AML due diligence, etc.)
- Submission dates, deadlines and resolution dates
- Assigned vetting teams and priority levels
- Status: Pending, Under Review, Approved, Rejected, Escalated

### 2. Analysis & Classification
- Automatically classifies each request into an actionable status label
- Flags overdue requests requiring immediate action
- Generates a weekly summary report printed to console
- Produces 5 visualisation charts

### 3. Excel Workbook
Generates a professional multi-sheet Excel tracker:
- **All Requests** — full dataset
- **Overdue - Action Required** — filtered overdue requests
- **High Priority Open** — high priority requests still in progress
- **Weekly KPI Summary** — key metrics at a glance

---

## Sample Weekly Report Output

```
============================================================
WEEKLY EXEMPTION REQUEST SUMMARY REPORT
Reference Date: 2025-04-01
============================================================

Total requests:       50
Overdue:              X   (*ACTION REQUIRED*)
Pending/In progress:  X
Approved:             X
Rejected:             X
```

---

## How to Run

```bash
# Clone the repo
git clone https://github.com/[your-username]/compliance-tracker.git
cd compliance-tracker

# Install dependencies
pip install -r requirements.txt

# Create folders
mkdir data outputs

# Run pipeline in order
python generate_data.py
python analyse.py
python generate_excel.py
```

---

## Tech Stack

- **Python** — pandas, NumPy, matplotlib, seaborn, openpyxl
- **Excel** — multi-sheet workbook with filtered views and KPI summary
- **Data Management** — status classification, deadline tracking, priority flagging

---

## Skills Demonstrated

- Compliance and exemption workflow simulation
- Automated status classification logic
- Business reporting and KPI summarisation
- Excel workbook generation with multiple filtered views
- Clean, documented, reproducible code
