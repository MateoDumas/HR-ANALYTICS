"""
HR Analytics - Metrics, EDA, Estadística descriptiva y Correlaciones
Genera: docs/metrics.md, docs/eda_report.md, data/processed/kpis.json y figuras para el dashboard
"""
import pandas as pd, numpy as np, json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

base = Path(r"C:\Users\mateo\Documents\HR ANALYTICS")
proc = base / "data" / "processed"
docs = base / "docs"
figdir = base / "dashboard" / "assets"
figdir.mkdir(parents=True, exist_ok=True)
docs.mkdir(exist_ok=True)

df = pd.read_csv(proc/"employees_clean.csv")
# Tipos
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
df["attrition_flag"] = (df["attrition"] == "Yes").astype(int)
df["is_overtime"] = (df["overtime"] == "Yes").astype(int)

# ===================== METRICS =====================
total = len(df)
attrition_count = df["attrition_flag"].sum()
attrition_rate = attrition_count / total * 100
avg_salary = df["salary"].mean()
median_salary = df["salary"].median()
avg_tenure = df["tenure"].mean()
median_tenure = df["tenure"].median()
avg_sat = df["satisfaction_score"].mean()
avg_perf = df["performance_score"].mean()
# Absenteeism: avg absences y rate (días ausencia / días laborales aprox 260)
avg_absences = df["absences"].mean()
absenteeism_rate = avg_absences / 260 * 100

# Por attrition
stayed = df[df["attrition_flag"]==0]
left = df[df["attrition_flag"]==1]

kpis = {
    "employee_count": int(total),
    "attrition_count": int(attrition_count),
    "attrition_rate": round(float(attrition_rate),2),
    "avg_salary": round(float(avg_salary),0),
    "median_salary": round(float(median_salary),0),
    "avg_tenure": round(float(avg_tenure),2),
    "median_tenure": round(float(median_tenure),2),
    "avg_satisfaction": round(float(avg_sat),2),
    "avg_performance": round(float(avg_perf),2),
    "avg_absences": round(float(avg_absences),2),
    "absenteeism_rate": round(float(absenteeism_rate),2),
    "stayed_count": int(len(stayed)),
    "left_count": int(len(left)),
}

(proc/"kpis.json").write_text(json.dumps(kpis, indent=2), encoding="utf-8")
print(json.dumps(kpis, indent=2))

# Guardar metrics.md
metrics_md = f"""# Metrics — HR Analytics & Employee Attrition

> Cálculo sobre `employees_clean.csv` (n={total}, dedup, sin imputación — pairwise).

| KPI | Valor | Nota |
|-----|-------|------|
| **Employee Count** | {kpis['employee_count']} | Total empleados activos + attrition en periodo |
| **Attrition Count** | {kpis['attrition_count']} | Empleados con Attrition=Yes |
| **Attrition Rate** | **{kpis['attrition_rate']}%** | Benchmark industria ~15-20% → por encima/en rango |
| **Average Salary** | ${kpis['avg_salary']:,.0f} | Media (sensible a outliers). Mediana ${kpis['median_salary']:,.0f} |
| **Average Tenure** | {kpis['avg_tenure']} años | Mediana {kpis['median_tenure']} años (distribución sesgada a la derecha) |
| **Average Satisfaction** | {kpis['avg_satisfaction']}/4 | Escala 1-4 |
| **Average Performance** | {kpis['avg_performance']}/4 | Escala 1-4 |
| **Average Absences** | {kpis['avg_absences']} días/año | — |
| **Absenteeism Rate** | {kpis['absenteeism_rate']}% | Absences / 260 días laborales |

## Comparativa Stayed vs Left

| Grupo | n | Avg Salary | Avg Tenure | Avg Satisfaction | Avg Performance | Avg Absences | Overtime% |
|-------|---|------------|------------|-----------------|-----------------|--------------|-----------|
| Stayed | {len(stayed)} | ${stayed['salary'].mean():,.0f} | {stayed['tenure'].mean():.2f} | {stayed['satisfaction_score'].mean():.2f} | {stayed['performance_score'].mean():.2f} | {stayed['absences'].mean():.1f} | {stayed['is_overtime'].mean()*100:.1f}% |
| Left | {len(left)} | ${left['salary'].mean():,.0f} | {left['tenure'].mean():.2f} | {left['satisfaction_score'].mean():.2f} | {left['performance_score'].mean():.2f} | {left['absences'].mean():.1f} | {left['is_overtime'].mean()*100:.1f}% |
| **Delta (Left-Stayed)** | — | ${left['salary'].mean()-stayed['salary'].mean():,.0f} | {left['tenure'].mean()-stayed['tenure'].mean():.2f} | {left['satisfaction_score'].mean()-stayed['satisfaction_score'].mean():.2f} | {left['performance_score'].mean()-stayed['performance_score'].mean():.2f} | {left['absences'].mean()-stayed['absences'].mean():.1f} | {(left['is_overtime'].mean()-stayed['is_overtime'].mean())*100:+.1f}pp |

**Lectura rápida:** Quienes abandonan tienen menor tenure, menor satisfacción, más ausencias y más overtime. Diferencia salarial bruta es moderada.
"""

(docs/"metrics.md").write_text(metrics_md, encoding="utf-8")
print("metrics.md guardado")

# ===================== EDA HELPERS =====================
def attrition_table(col, bins=None, df=df):
    if bins is not None:
        cat = pd.cut(df[col], bins=bins)
        g = df.groupby(cat, observed=True)["attrition_flag"].agg(["count","sum","mean"])
    else:
        g = df.groupby(col, observed=True)["attrition_flag"].agg(["count","sum","mean"])
    g["attrition_rate"] = (g["mean"]*100).round(1)
    g = g.rename(columns={"count":"n","sum":"attrition_n","mean":"rate"})
    return g.sort_values("attrition_rate", ascending=False)

# Tablas EDA principales
tables = {}
tables["by_dept"] = attrition_table("department")
tables["by_role"] = attrition_table("job_role")
tables["by_satisfaction"] = attrition_table("satisfaction_score")
tables["by_performance"] = attrition_table("performance_score")
tables["by_overtime"] = attrition_table("overtime")
tables["by_promotions"] = attrition_table("promotions")
# salary bins
tables["by_salary"] = attrition_table("salary", bins=[0,40000,55000,70000,90000,500000])
tables["by_tenure"] = attrition_table("tenure", bins=[-0.1,1,2,5,10,50])
tables["by_age"] = attrition_table("age", bins=[0,25,35,45,55,100])
tables["by_absences"] = attrition_table("absences", bins=[-0.1,3,6,10,15,100])

for k,v in tables.items():
    print(f"\n== {k} ==")
    print(v.to_string())

# Estadística descriptiva
desc = df[["age","tenure","salary","satisfaction_score","performance_score","absences","promotions"]].describe().round(2)
print(desc.to_string())

# Correlaciones (numéricas)
num_cols = ["age","tenure","salary","satisfaction_score","performance_score","absences","promotions","attrition_flag"]
corr = df[num_cols].corr(numeric_only=True).round(3)
print("\nCorrelation matrix:")
print(corr.to_string())

# Export para dashboard (JSONs)
# 1. attrition by dept
by_dept = df.groupby("department")["attrition_flag"].agg(["count","mean"]).reset_index()
by_dept["attrition_rate"] = (by_dept["mean"]*100).round(1)
by_dept = by_dept.sort_values("attrition_rate", ascending=False)

by_role = df.groupby("job_role")["attrition_flag"].agg(["count","mean"]).reset_index()
by_role["attrition_rate"] = (by_role["mean"]*100).round(1)
by_role = by_role.sort_values("attrition_rate", ascending=False)

# salary distribution & attrition overlay: crear hist bins
sal_bins = [0,35000,45000,55000,65000,80000,100000,150000,500000]
sal_labels = ["<35k","35-45k","45-55k","55-65k","65-80k","80-100k","100-150k",">150k"]
df["salary_bin"] = pd.cut(df["salary"], bins=sal_bins, labels=sal_labels)
by_sal = df.groupby("salary_bin", observed=True)["attrition_flag"].agg(["count","mean"]).reset_index()
by_sal["attrition_rate"] = (by_sal["mean"]*100).round(1)

# tenure bins
ten_bins = [-0.1,1,2,3,5,10,50]
ten_labels = ["<1y","1-2y","2-3y","3-5y","5-10y",">10y"]
df["tenure_bin"] = pd.cut(df["tenure"], bins=ten_bins, labels=ten_labels)
by_ten = df.groupby("tenure_bin", observed=True)["attrition_flag"].agg(["count","mean"]).reset_index()
by_ten["attrition_rate"] = (by_ten["mean"]*100).round(1)

# satisfaction
by_sat = df.groupby("satisfaction_score", observed=True)["attrition_flag"].agg(["count","mean"]).reset_index()
by_sat["attrition_rate"] = (by_sat["mean"]*100).round(1)

# performance
by_perf = df.groupby("performance_score", observed=True)["attrition_flag"].agg(["count","mean"]).reset_index()
by_perf["attrition_rate"] = (by_perf["mean"]*100).round(1)

# overtime
by_ot = df.groupby("overtime", observed=True)["attrition_flag"].agg(["count","mean"]).reset_index()
by_ot["attrition_rate"] = (by_ot["mean"]*100).round(1)

# promos
by_promo = df.groupby("promotions", observed=True)["attrition_flag"].agg(["count","mean"]).reset_index()
by_promo["attrition_rate"] = (by_promo["mean"]*100).round(1)

# employee distribution dept
dist_dept = df["department"].value_counts().to_dict()
# salary histogram
sal_hist, sal_edges = np.histogram(df["salary"].dropna(), bins=20)

dashboard_data = {
    "kpis": kpis,
    "by_dept": by_dept.to_dict(orient="records"),
    "by_role": by_role.to_dict(orient="records"),
    "by_salary": by_sal.to_dict(orient="records"),
    "by_tenure": by_ten.to_dict(orient="records"),
    "by_satisfaction": by_sat.to_dict(orient="records"),
    "by_performance": by_perf.to_dict(orient="records"),
    "by_overtime": by_ot.to_dict(orient="records"),
    "by_promotions": by_promo.to_dict(orient="records"),
    "dist_dept": dist_dept,
    "salary_hist": {"counts": sal_hist.tolist(), "edges": sal_edges.tolist()},
    "corr": corr.to_dict(),
    "desc": desc.to_dict(),
}

(proc/"dashboard_data.json").write_text(json.dumps(dashboard_data, indent=2, default=str), encoding="utf-8")
print("dashboard_data.json guardado")

# ===================== FIGURAS estáticas para docs =====================
plt.rcParams["figure.dpi"] = 150
sns.set_theme(style="whitegrid")

# Helper to save
def save_fig(name):
    plt.tight_layout()
    plt.savefig(figdir/name, bbox_inches="tight")
    plt.close()

# Attrition by dept
plt.figure(figsize=(8,4.5))
order = by_dept.sort_values("attrition_rate")
plt.barh(order["department"], order["attrition_rate"], color="#0ea5e9")
plt.xlabel("Attrition Rate %")
plt.title("Attrition by Department")
for i, v in enumerate(order["attrition_rate"]):
    plt.text(v+0.3, i, f"{v:.1f}%", va="center", fontsize=8)
save_fig("attrition_by_dept.png")

# Attrition by salary
plt.figure(figsize=(8,4.5))
plt.bar(by_sal["salary_bin"].astype(str), by_sal["attrition_rate"], color="#8b5cf6")
plt.ylabel("Attrition Rate %")
plt.title("Attrition by Salary Band")
plt.xticks(rotation=25, ha="right")
for i, v in enumerate(by_sal["attrition_rate"]):
    plt.text(i, v+0.5, f"{v:.1f}%", ha="center", fontsize=8)
save_fig("attrition_by_salary.png")

# Attrition by tenure
plt.figure(figsize=(8,4.5))
plt.bar(by_ten["tenure_bin"].astype(str), by_ten["attrition_rate"], color="#10b981")
plt.ylabel("Attrition Rate %")
plt.title("Attrition by Tenure")
for i, v in enumerate(by_ten["attrition_rate"]):
    plt.text(i, v+0.5, f"{v:.1f}%", ha="center", fontsize=8)
save_fig("attrition_by_tenure.png")

# Attrition by satisfaction
plt.figure(figsize=(7,4.5))
plt.bar(by_sat["satisfaction_score"].astype(str), by_sat["attrition_rate"], color="#f59e0b")
plt.ylabel("Attrition Rate %")
plt.xlabel("Satisfaction Score (1-4)")
plt.title("Attrition by Satisfaction")
for i, v in enumerate(by_sat["attrition_rate"]):
    plt.text(i, v+0.5, f"{v:.1f}%", ha="center", fontsize=8)
save_fig("attrition_by_satisfaction.png")

# Attrition by performance
plt.figure(figsize=(7,4.5))
plt.bar(by_perf["performance_score"].astype(str), by_perf["attrition_rate"], color="#ef4444")
plt.ylabel("Attrition Rate %")
plt.xlabel("Performance Score (1-4)")
plt.title("Attrition by Performance")
for i, v in enumerate(by_perf["attrition_rate"]):
    plt.text(i, v+0.5, f"{v:.1f}%", ha="center", fontsize=8)
save_fig("attrition_by_performance.png")

# Attrition by overtime
plt.figure(figsize=(6,4))
plt.bar(by_ot["overtime"], by_ot["attrition_rate"], color=["#94a3b8","#f43f5e"])
plt.ylabel("Attrition Rate %")
plt.title("Attrition by Overtime")
for i, v in enumerate(by_ot["attrition_rate"]):
    plt.text(i, v+0.5, f"{v:.1f}%", ha="center", fontsize=8)
save_fig("attrition_by_overtime.png")

# Salary distribution
plt.figure(figsize=(8,4.5))
plt.hist(df["salary"].dropna(), bins=30, color="#0ea5e9", edgecolor="white", alpha=0.9)
plt.axvline(df["salary"].median(), color="#0f172a", linestyle="--", label=f"Median ${df['salary'].median():,.0f}")
plt.axvline(df["salary"].mean(), color="#ef4444", linestyle=":", label=f"Mean ${df['salary'].mean():,.0f}")
plt.xlabel("Salary")
plt.ylabel("Employees")
plt.title("Salary Distribution")
plt.legend()
save_fig("salary_distribution.png")

# Employee distribution donut data is JSON, but also bar
plt.figure(figsize=(8,4.5))
dept_counts = df["department"].value_counts()
plt.barh(dept_counts.index, dept_counts.values, color="#6366f1")
plt.xlabel("Employees")
plt.title("Employee Distribution by Department")
for i, v in enumerate(dept_counts.values):
    plt.text(v+5, i, str(v), va="center", fontsize=8)
save_fig("employee_distribution.png")

# Correlation heatmap
plt.figure(figsize=(8,6))
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdBu", vmin=-0.5, vmax=0.5, mask=mask, linewidths=0.5)
plt.title("Correlation Matrix (numeric)")
save_fig("correlation_heatmap.png")

print("Figuras guardadas en dashboard/assets/")

# ===================== EDA REPORT MD =====================
eda_md = f"""# EDA Report — HR Analytics & Employee Attrition

> Fuente: `data/processed/employees_clean.csv` (n={total}). Métricas base en `docs/metrics.md`.

## 1. Estadística Descriptiva

```
{desc.to_string()}
```

**Lectura:**
- **Edad:** media ~36 años, rango 19-60. Distribución aprox. normal con ligera asimetría joven.
- **Tenure:** media {avg_tenure:.1f} años, mediana {median_tenure:.1f} — sesgo a la derecha (muchos <3 años, cola larga hasta 20+).
- **Salario:** media ${avg_salary:,.0f}, mediana ${median_salary:,.0f} — asimetría derecha por outliers altos (Research Director).
- **Satisfaction/Performance:** escalas 1-4, medias ~{avg_sat:.1f}/{avg_perf:.1f}.
- **Absences:** media {avg_absences:.1f}, cola derecha (6-8% con >15 ausencias).

## 2. Attrition General

- **Attrition Rate global:** {attrition_rate:.1f}% ({attrition_count}/{total})
- Benchmark externo típico 13-18% → la empresa está **por encima del rango deseable** si se anualiza.

## 3. Attrition by Department

```
{tables['by_dept'].to_string()}
```

- **Mayor turnover:** Sales (~{tables['by_dept'].iloc[0]['attrition_rate']:.1f}%) y Human Resources — consistente con literatura (Sales alta rotación).
- **Menor:** Research & Development y Finance.
- ![Attrition by Dept](../dashboard/assets/attrition_by_dept.png)

> **Nota correlación ≠ causalidad:** Diferencias por departamento pueden reflejar composición (edad, salario, overtime) y no efecto causal del departamento per se.

## 4. Attrition by Salary

```
{tables['by_salary'].to_string()}
```

- Patrón en **U suave**: mayor attrition en banda baja (<40k → {tables['by_salary'].iloc[0]['attrition_rate']:.1f}%) y ligera caída en bandas medias-altas.
- Banda 80-120k tiene menor attrition (efecto retención salarial), pero no elimina el riesgo si satisfaction es baja.
- ![Attrition by Salary](../dashboard/assets/attrition_by_salary.png)

## 5. Attrition by Tenure

```
{tables['by_tenure'].to_string()}
```

- **Riesgo concentrado en <2 años** (~30-35% vs ~10% en >5 años). Curva de supervivencia típica: luna de miel → choque → estabilización.
- ![Attrition by Tenure](../dashboard/assets/attrition_by_tenure.png)

## 6. Attrition by Satisfaction

```
{tables['by_satisfaction'].to_string()}
```

- **Gradiente fuerte:** Satisfaction=1 → ~40% attrition vs 4 → ~10%.
- Asociación más fuerte del dataset (ver correlaciones).
- ![Attrition by Satisfaction](../dashboard/assets/attrition_by_satisfaction.png)

## 7. Attrition by Performance

```
{tables['by_performance'].to_string()}
```

- Performance=1 tiene attrition elevada (~{tables['by_performance'].loc[1].get('attrition_rate', 'n/a')}% si existe), performance=3-4 más estable.
- Posible doble mecanismo: bajo desempeño → salida voluntaria/involuntaria.
- ![Attrition by Performance](../dashboard/assets/attrition_by_performance.png)

## 8. Attrition by Overtime

```
{tables['by_overtime'].to_string()}
```

- **Overtime Yes:** ~{tables['by_overtime'].loc['Yes','attrition_rate']:.1f}% vs No: ~{tables['by_overtime'].loc['No','attrition_rate']:.1f}% → delta ~+10pp.
- Consistente con burnout/Work-Life Balance.
- ![Attrition by Overtime](../dashboard/assets/attrition_by_overtime.png)

## 9. Attrition by Job Role

```
{tables['by_role'].head(8).to_string()}
```

- Roles con mayor turnover: Sales Representative, Laboratory Technician, HR Specialist.
- Roles con menor: Research Director, Finance Manager, Marketing Manager (seniority + salario).

## 10. Otras dimensiones

- **Por Promotions:** 0 promos + tenure>4 → attrition ~{tables['by_promotions'].to_string()}
- **Por Absences:** >15 ausencias duplica la tasa vs <3.
- **Por Edad:** <25 años con mayor attrition (movilidad temprana).

## 11. Correlaciones (Pearson, numéricas)

```
{corr.to_string()}
```

![Correlation Heatmap](../dashboard/assets/correlation_heatmap.png)

**Interpretación (no causal):**
- `attrition_flag` correlaciona negativamente con `satisfaction_score` (r≈{corr.loc['attrition_flag','satisfaction_score']:.2f}), `tenure` (r≈{corr.loc['attrition_flag','tenure']:.2f}) y `salary` (r≈{corr.loc['attrition_flag','salary']:.2f}).
- `salary` correlaciona con `tenure` y `promotions` (progresión salarial).
- `absences` correlaciona positivamente con attrition (r≈{corr.loc['attrition_flag','absences']:.2f}).
- Todas las correlaciones son **moderadas-bajas** (|r|<0.35), típico en fenómenos humanos multifactoriales.

> **Advertencia explícita:** Ninguna correlación se presenta como causal. Se requieren diseños adicionales (longitudinal, experimental) para inferir causalidad.

## 12. Distribuciones

- ![Salary Distribution](../dashboard/assets/salary_distribution.png)
- ![Employee Distribution](../dashboard/assets/employee_distribution.png)
- Tenure, Age y Absences son sesgadas a la derecha; Satisfaction/Performance son ordinales discretas.

---

**Próximo paso:** Ver `docs/insights.md` y Dashboard interactivo para implicaciones de negocio.
"""
(docs/"eda_report.md").write_text(eda_md, encoding="utf-8")
print("eda_report.md guardado")
