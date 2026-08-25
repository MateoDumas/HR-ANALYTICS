# HR Analytics & Employee Attrition

> Proyecto profesional de **Data Analytics** para Recursos Humanos — entiende por qué los empleados abandonan, dónde ocurre, qué patrones existen y qué puede hacer Dirección. **Sin Machine Learning.** Enfoque en estadística descriptiva, EDA y storytelling ejecutivo.

[![Dashboard](https://img.shields.io/badge/Dashboard-Live-0ea5e9?style=for-the-badge)](#dashboard)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB)](#stack)
[![Data](https://img.shields.io/badge/Employees-1470-10b981)](#data)

---

## Business Problem

La empresa quiere entender:
- ¿Por qué los empleados abandonan?
- ¿Qué departamentos tienen mayor turnover?
- ¿Cómo se relaciona salario y permanencia?
- ¿Si las promociones afectan la retención?
- ¿Qué relación existe entre satisfacción y attrition?
- ¿Qué perfiles presentan mayor riesgo?

---

## KPIs Principales

| KPI | Valor |
|-----|-------|
| **Employees** | 1,470 |
| **Attrition Rate** | **27.7%** (407 bajas) |
| **Average Salary** | $76,628 (mediana $71,300) |
| **Average Tenure** | 3.25 años (mediana 2.3) |
| **Average Satisfaction** | 2.82 / 4 |
| **Average Performance** | 2.97 / 4 |
| **Absenteeism Rate** | 2.73% (7.1 días/año) |

> Detalle: [`docs/metrics.md`](docs/metrics.md)

---

## Estructura del Proyecto

```
HR ANALYTICS/
├── data/
│   ├── raw/                          # 6 CSVs sintéticos (con issues intencionales)
│   │   ├── employees.csv             # tabla principal (1475 → 1470 dedup)
│   │   ├── performance.csv
│   │   ├── salaries.csv
│   │   ├── attendance.csv
│   │   ├── promotions.csv
│   │   └── employee_satisfaction.csv
│   └── processed/
│       ├── employees_clean.csv       # dedup + tipos + dept normalizado (nulls preservados)
│       ├── employees_clean_imputed.csv  # + imputación mediana (para dashboard)
│       ├── kpis.json
│       └── dashboard_data.json
├── docs/
│   ├── data_quality_report.md        # nulls, duplicados, tipos, outliers, inconsistencias
│   ├── metrics.md                    # KPIs + comparativa stayed vs left
│   ├── eda_report.md                 # EDA completa + distribuciones + correlaciones
│   ├── insights.md                   # 8 business insights (Finding/Evidence/Impact/Recommendation)
│   └── executive_report.md           # informe ejecutivo para HR management
├── dashboard/
│   ├── index.html                    # HR Analytics Dashboard (Chart.js, filtros vivos)
│   └── assets/                       # 9 figuras PNG para docs
├── notebooks/
│   ├── 01_data_quality.ipynb
│   └── 02_eda.ipynb                  # (plantilla — análisis principal en .py)
├── generate_data.py                  # generador de datos sintéticos
├── data_quality_report.py            # auditoría + limpieza
├── analysis.py                       # metrics + EDA + figuras + JSONs
└── README.md
```

---

## Data

**6 datasets** generados con `generate_data.py` (seed 42, N=1,470 + 5 duplicados intencionales):

| Archivo | Filas | Campos clave |
|---------|-------|--------------|
| `employees.csv` | 1,475 | employee_id, department, job_role, age, salary, tenure, performance_score, satisfaction_score, absences, promotions, overtime, attrition |
| `performance.csv` | 1,475 | employee_id, review_date, performance_score, manager_rating, goals_achieved_pct |
| `salaries.csv` | 1,475 | employee_id, salary, effective_date, pay_grade, bonus_pct |
| `attendance.csv` | 1,475 | employee_id, year, absences, late_arrivals, remote_days_pct |
| `promotions.csv` | 769 | employee_id, promotion_date, old_role, new_role (solo empleados con ≥1 promo) |
| `employee_satisfaction.csv` | 1,475 | employee_id, survey_date, satisfaction_score, work_life_balance, environment_satisfaction |

Issues intencionales para Data Quality: duplicados, `salary` con coma (string), `department` inconsistente (`sales`, `Research and Development`, ` HR`), nulls 0.5-0.7%, outliers salariales.

---

## Data Quality

Auditoría completa en [`docs/data_quality_report.md`](docs/data_quality_report.md):

- **Nulls:** satisfaction 10 (0.68%), performance 8 (0.54%), salary 7 (0.47%)
- **Duplicados:** 5 por `employee_id` → eliminados (keep first)
- **Tipos:** `salary` object→numeric (`str.replace(",","")`)
- **Inconsistencias:** 3 variantes de `department` → normalizado a 6 canónicos
- **Outliers:** IQR — 4 salarios >2× mediana se preservan (plausibles)
- **Outputs:** `employees_clean.csv` + `employees_clean_imputed.csv`

---

## EDA & Estadística

Ver [`docs/eda_report.md`](docs/eda_report.md) y figuras en `dashboard/assets/`:

- Attrition by **Department / Salary / Tenure / Satisfaction / Performance / Overtime / Job Role**
- Estadística descriptiva, distribuciones (tenure/salary sesgadas derecha), correlaciones Pearson
- **Importante:** correlación ≠ causalidad — todas |r|<0.10, fenómeno multifactorial

Highlights:
- Finance 34.3%, Sales 31.0% vs Marketing 22.9%
- <40k → 39% attrition vs >90k → 23.7%
- 1-2 años → 34.1% vs 2-5 años → 24.5%
- Sat 1 → 37.8% vs Sat 3 → 23.1%
- Overtime Yes 32.9% vs No 25.8%

---

## Dashboard

**[`dashboard/index.html`](dashboard/index.html)** — abre el archivo en el navegador (no requiere servidor, pero `fetch` de CSV funciona mejor con `python -m http.server`).

**KPIs:** Employees, Attrition Rate, Average Salary, Average Tenure, Average Satisfaction

**Charts:**
- Attrition by Department / Salary / Tenure / Satisfaction
- Employee Distribution (doughnut) / Salary Distribution (histograma)
- Attrition by Overtime & Performance
- Tabla Job Role + correlación

**Filtros vivos:** Departamento, Satisfacción, Overtime, Salario — KPIs y gráficos reaccionan en tiempo real.

Para servir local:
```bash
python -m http.server 8000
# abrir http://localhost:8000/dashboard/
```

---

## Business Insights

8 insights en [`docs/insights.md`](docs/insights.md), cada uno con **Finding / Evidence / Business Impact / Recommendation**:

1. Sales y Finance lideran la fuga
2. Ventana crítica: primeros 2 años
3. Satisfacción baja multiplica el riesgo
4. Overtime acelera el abandono (+7pp)
5. Salario bajo dispara attrition, pero salario alto no blinda
6. Absentismo >15 días como early warning (39.4%)
7. Estancamiento sin promoción
8. Perfil de alto riesgo combinado (joven + bajo salario + baja tenure + baja sat + overtime)

---

## Informe Ejecutivo

[`docs/executive_report.md`](docs/executive_report.md) responde:

- **What is happening?** 27.7% attrition, $7-10M coste estimado
- **Where is it happening?** Sales/Finance, roles Sales Rep / Financial Analyst
- **What patterns exist?** Tenure, satisfacción, salario, overtime, absentismo
- **What should management investigate?** Entrevistas salida, auditoría carga, equidad salarial
- **What actions could be considered?** P0 (onboarding 90d, pulse, tope overtime), P1 (banda <55k, alertas), P2 (carrera dual)

---

## Cómo Reproducir

```bash
# 1. Generar datos (ya generados en data/raw/)
python generate_data.py

# 2. Auditoría y limpieza
python data_quality_report.py

# 3. Métricas, EDA, figuras y JSONs
python analysis.py

# 4. Abrir dashboard
start dashboard/index.html
# o
python -m http.server 8000
```

**Stack:** Python 3.12, pandas 3.x, numpy, matplotlib, seaborn, Chart.js 4.x (CDN)

---

## Stack

- **Python** — pandas, numpy, matplotlib, seaborn
- **Frontend** — HTML/CSS vanilla + Chart.js (sin build)
- **Datos** — CSVs sintéticos con patrones realistas (no ML)

---

## Autor

Proyecto construido como portfolio de Data Analytics — HR domain. Datos sintéticos, metodología aplicable a datos reales.
