# Metrics — HR Analytics & Employee Attrition

> Cálculo sobre `employees_clean.csv` (n=1470, dedup, sin imputación — pairwise).

| KPI | Valor | Nota |
|-----|-------|------|
| **Employee Count** | 1470 | Total empleados activos + attrition en periodo |
| **Attrition Count** | 407 | Empleados con Attrition=Yes |
| **Attrition Rate** | **27.69%** | Benchmark industria ~15-20% → por encima/en rango |
| **Average Salary** | $76,628 | Media (sensible a outliers). Mediana $71,300 |
| **Average Tenure** | 3.25 años | Mediana 2.3 años (distribución sesgada a la derecha) |
| **Average Satisfaction** | 2.82/4 | Escala 1-4 |
| **Average Performance** | 2.97/4 | Escala 1-4 |
| **Average Absences** | 7.1 días/año | — |
| **Absenteeism Rate** | 2.73% | Absences / 260 días laborales |

## Comparativa Stayed vs Left

| Grupo | n | Avg Salary | Avg Tenure | Avg Satisfaction | Avg Performance | Avg Absences | Overtime% |
|-------|---|------------|------------|-----------------|-----------------|--------------|-----------|
| Stayed | 1063 | $77,880 | 3.30 | 2.87 | 2.99 | 6.9 | 24.7% |
| Left | 407 | $73,346 | 3.13 | 2.67 | 2.93 | 7.7 | 31.7% |
| **Delta (Left-Stayed)** | — | $-4,534 | -0.17 | -0.20 | -0.06 | 0.8 | +7.0pp |

**Lectura rápida:** Quienes abandonan tienen menor tenure, menor satisfacción, más ausencias y más overtime. Diferencia salarial bruta es moderada.
