# HR Analytics & Employee Attrition

> End-to-end **Data Analytics** project for Human Resources — understand why employees leave, where turnover happens, what patterns exist, and what management can do. **No Machine Learning.** Focus on descriptive statistics, EDA, and executive storytelling.

[![Dashboard](https://img.shields.io/badge/Dashboard-Live-0ea5e9?style=for-the-badge)](dashboard/index.html)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB)](#stack)
[![Data](https://img.shields.io/badge/Employees-1470-10b981)](#data)
[![No ML](https://img.shields.io/badge/ML-None-lightgrey)](#business-insights)

Live Dashboard → `dashboard/index.html` (Chart.js, interactive filters) | Executive Report → [`docs/executive_report.md`](docs/executive_report.md)

![HR Analytics dashboard with filters, KPIs and attrition by department and salary band](docs/dashboard.png)

---

## Business Problem

The company wants to understand:
- Why employees leave
- Which departments have the highest turnover
- How salary relates to retention
- Whether promotions affect retention
- The relationship between satisfaction and attrition
- Which profiles are at highest risk

---

## Key KPIs

| KPI | Value |
|-----|-------|
| **Employees** | 1,470 |
| **Attrition Rate** | **27.7%** (407 leavers) |
| **Average Salary** | $76,628 (median $71,300) |
| **Average Tenure** | 3.25 years (median 2.3) |
| **Average Satisfaction** | 2.82 / 4 |
| **Average Performance** | 2.97 / 4 |
| **Absenteeism Rate** | 2.73% (7.1 days/year) |

> Details: [`docs/metrics.md`](docs/metrics.md)

---

## Project Structure

```
HR ANALYTICS/
├── data/
│   ├── raw/                          # 6 synthetic CSVs (with intentional quality issues)
│   │   ├── employees.csv             # main table (1475 → 1470 after dedup)
│   │   ├── performance.csv
│   │   ├── salaries.csv
│   │   ├── attendance.csv
│   │   ├── promotions.csv
│   │   └── employee_satisfaction.csv
│   └── processed/
│       ├── employees_clean.csv       # dedup + type fixes + dept normalization (nulls preserved)
│       ├── employees_clean_imputed.csv  # + median imputation (for dashboard)
│       ├── kpis.json
│       └── dashboard_data.json
├── docs/
│   ├── data_quality_report.md        # nulls, duplicates, types, outliers, inconsistencies
│   ├── metrics.md                    # KPIs + stayed vs left comparison
│   ├── eda_report.md                 # full EDA + distributions + correlations
│   ├── insights.md                   # 8 business insights (Finding/Evidence/Impact/Recommendation)
│   └── executive_report.md           # executive report for HR management
├── dashboard/
│   ├── index.html                    # HR Analytics Dashboard (Chart.js, live filters)
│   └── assets/                       # 9 PNG figures for docs
├── notebooks/
│   ├── 01_data_quality.ipynb
│   └── 02_eda.ipynb
├── generate_data.py                  # synthetic data generator
├── data_quality_report.py            # audit + cleaning
├── analysis.py                       # metrics + EDA + figures + JSONs
└── README.md
```

---

## Data

**6 datasets** generated with `generate_data.py` (seed 42, N=1,470 + 5 intentional duplicates):

| File | Rows | Key Fields |
|------|------|------------|
| `employees.csv` | 1,475 | employee_id, department, job_role, age, salary, tenure, performance_score, satisfaction_score, absences, promotions, overtime, attrition |
| `performance.csv` | 1,475 | employee_id, review_date, performance_score, manager_rating, goals_achieved_pct |
| `salaries.csv` | 1,475 | employee_id, salary, effective_date, pay_grade, bonus_pct |
| `attendance.csv` | 1,475 | employee_id, year, absences, late_arrivals, remote_days_pct |
| `promotions.csv` | 769 | employee_id, promotion_date, old_role, new_role (only employees with ≥1 promotion) |
| `employee_satisfaction.csv` | 1,475 | employee_id, survey_date, satisfaction_score, work_life_balance, environment_satisfaction |

Intentional quality issues for the Data Quality track: duplicates, `salary` with comma as string, inconsistent `department` (`sales`, `Research and Development`, ` HR`), 0.5-0.7% nulls, salary outliers.

---

## Data Quality

Full audit in [`docs/data_quality_report.md`](docs/data_quality_report.md):

- **Nulls:** satisfaction 10 (0.68%), performance 8 (0.54%), salary 7 (0.47%)
- **Duplicates:** 5 by `employee_id` → removed (keep first)
- **Types:** `salary` object→numeric (`str.replace(",","")`)
- **Inconsistencies:** 3 `department` variants → normalized to 6 canonical values
- **Outliers:** IQR — 4 salaries >2× median preserved (plausible for Research Directors)
- **Outputs:** `employees_clean.csv` + `employees_clean_imputed.csv`

---

## EDA & Statistics

See [`docs/eda_report.md`](docs/eda_report.md) and figures in `dashboard/assets/`:

- Attrition by **Department / Salary / Tenure / Satisfaction / Performance / Overtime / Job Role**
- Descriptive statistics, distributions (tenure/salary right-skewed), Pearson correlations
- **Important:** correlation ≠ causation — all |r|<0.10, multifactorial phenomenon

Highlights:
- Finance 34.3%, Sales 31.0% vs Marketing 22.9%
- <40k → 39% attrition vs >90k → 23.7%
- 1-2 years tenure → 34.1% vs 2-5 years → 24.5%
- Satisfaction 1 → 37.8% vs Satisfaction 3 → 23.1%
- Overtime Yes 32.9% vs No 25.8%

---

## Dashboard

**[`dashboard/index.html`](dashboard/index.html)** — open in browser (no build required, but `fetch` for CSV works best with `python -m http.server`).

**KPIs:** Employees, Attrition Rate, Average Salary, Average Tenure, Average Satisfaction

**Charts:**
- Attrition by Department / Salary / Tenure / Satisfaction
- Employee Distribution (donut) / Salary Distribution (histogram)
- Attrition by Overtime & Performance
- Job Role breakdown + correlation

**Live filters:** Department, Satisfaction, Overtime, Salary — KPIs and charts update in real time.

Serve locally:
```bash
python -m http.server 8000
# open http://localhost:8000/dashboard/
```

---

## Business Insights

8 insights in [`docs/insights.md`](docs/insights.md), each with **Finding / Evidence / Business Impact / Recommendation**:

1. Sales and Finance lead attrition
2. Critical window: first 2 years
3. Low satisfaction multiplies risk
4. Overtime accelerates attrition (+7pp)
5. Low salary drives attrition, but high salary doesn't guarantee retention
6. Absenteeism >15 days as early warning (39.4%)
7. Stagnation without promotion
8. Combined high-risk profile (young + low salary + low tenure + low satisfaction + overtime)

---

## Executive Report

[`docs/executive_report.md`](docs/executive_report.md) answers:

- **What is happening?** 27.7% attrition, ~$7-10M estimated cost
- **Where is it happening?** Sales/Finance, roles Sales Rep / Financial Analyst
- **What patterns exist?** Tenure, satisfaction, salary, overtime, absenteeism
- **What should management investigate?** Exit interviews, workload audit, pay equity
- **What actions could be considered?** P0 (90-day onboarding, pulse surveys, overtime cap), P1 (<55k band, alerts), P2 (dual career path)

---

## Reproduce

```bash
# 1. Generate data (already in data/raw/)
python generate_data.py

# 2. Audit and clean
python data_quality_report.py

# 3. Metrics, EDA, figures and JSONs
python analysis.py

# 4. Open dashboard
start dashboard/index.html
# or
python -m http.server 8000
```

**Stack:** Python 3.12, pandas 3.x, numpy, matplotlib, seaborn, Chart.js 4.x (CDN)

---

## Stack

- **Python** — pandas, numpy, matplotlib, seaborn
- **Frontend** — HTML/CSS vanilla + Chart.js (no build)
- **Data** — synthetic CSVs with realistic patterns (no ML)

---

## Author

Portfolio Data Analytics project — HR domain. Synthetic data, methodology transferable to real data.
