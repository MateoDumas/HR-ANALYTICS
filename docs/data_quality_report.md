# Data Quality Report — HR Analytics & Employee Attrition

**Fecha:** 2025-12-31  
**Datasets evaluados:** `employees.csv` (tabla principal), `performance.csv`, `salaries.csv`, `attendance.csv`, `promotions.csv`, `employee_satisfaction.csv`  
**Filas raw (employees):** 1475 | **Filas clean (dedup):** 1470 | **Duplicados eliminados:** 5

---

## 1. Resumen Ejecutivo

La auditoría detectó **problemas moderados pero controlables** que no invalidan el análisis si se corrigen. Los hallazgos principales son duplicados por `employee_id`, tipos mixtos en `salary`, inconsistencias en `department` y outliers legítimos (no errores).

> **Conclusión:** Dataset apto para análisis tras limpieza documentada. Se preservan outliers salariales por ser plausibles (ej. Research Director).

---

## 2. Nulls (valores faltantes)

| Columna | Nulls | % |
|---------|-------|---|
| employee_id | 0 | 0.00% |
| department | 0 | 0.00% |
| job_role | 0 | 0.00% |
| age | 0 | 0.00% |
| gender | 0 | 0.00% |
| marital_status | 0 | 0.00% |
| education_level | 0 | 0.00% |
| hire_date | 0 | 0.00% |
| tenure | 0 | 0.00% |
| salary | 7 | 0.47% |
| overtime | 0 | 0.00% |
| attrition | 0 | 0.00% |
| tenure_years | 0 | 0.00% |
| satisfaction_score | 10 | 0.68% |
| performance_score | 8 | 0.54% |
| absences | 0 | 0.00% |
| promotions | 0 | 0.00% |

**Observaciones:**
- `satisfaction_score`: 10 nulls (0.68%) — corresponde a 10 filas intencionales para simular encuesta no respondida.
- `performance_score`: 8 nulls (0.54%)
- `salary`: 7 nulls (0.47%) — 7 filas sin dato salarial.
- `absences`, `promotions`, etc. sin nulls excepto derivados.

**Tratamiento:** Para KPIs y EDA se calculó sobre datos no-nulos (pairwise). Para el dashboard se generó `employees_clean_imputed.csv` imputando mediana (numéricos) y moda donde aplica. No se imputó `attrition` (target) ni `department`.

---

## 3. Duplicados

- **Filas exactamente duplicadas:** 5
- **Duplicados por `employee_id`:** 5 (5 `employee_id` repetidos intencionalmente)

**Tratamiento:** `drop_duplicates(subset=['employee_id'], keep='first')` — se conserva la primera ocurrencia. Validado que no hay colisión de información relevante.

---

## 4. Tipos de Datos Incorrectos

| Columna | Tipo raw | Problema | Corrección |
|---------|----------|----------|------------|
| `salary` | object (mixto int/string) | 10 valores con formato `"64,200"` (coma) impedían conversión numérica | `pd.to_numeric(str.replace(",",""), errors='coerce')` |
| `hire_date` | object (string) | Fecha como string | `pd.to_datetime` en análisis |
| `tenure` | float64 | OK | — |
| `satisfaction_score` / `performance_score` | float64 (con NaN) | OK | — |

**Evidencia:** `employees["salary"].astype(str).str.contains(",").sum() = 10`

---

## 5. Inconsistencias en `department`

**Conteo raw:**

```
department
Sales                       477
Research & Development      385
Operations                  181
Marketing                   176
Finance                     138
Human Resources             100
 HR                           6
sales                         6
Research and Development      6
```

**Problemas:**
- `"sales"` (minúscula) → debe ser `"Sales"` (6 casos)
- `"Research and Development"` (sin `&`) → `"Research & Development"` (6 casos)
- `" HR"` (espacio líder) → `"Human Resources"` (6 casos)

**Tratamiento:** `strip()` + diccionario de mapeo + normalización case-insensitive. Post-limpieza: 6 departamentos únicos, todos canónicos.

---

## 6. Outliers

Método: **IQR (1.5×IQR)** — se reportan, no se eliminan automáticamente.

| Variable | Q1 | Q3 | IQR | Outliers | % | Interpretación |
|----------|----|----|-----|----------|---|----------------|
| `salary` | 53,400 | 94,200 | 40,800 | 17 | 1.2% | 4 salarios >2× la mediana (Research Director) y 4 <0.6× — plausibles, se mantienen. |
| `absences` | 4.0 | 9.0 | 5.0 | 73 | 5.0% | Cola derecha por empleados con >20 ausencias (posible causa médica/attrition). |
| `tenure` | 0.9 | 4.5 | 3.6 | 71 | Tenures >15 años son raros pero válidos. |
| `age` | 29 | 42 | 13 | 0 | Sin outliers relevantes. |

> **Decisión:** No se eliminan outliers. Se señalan en EDA y se usan medianas para KPIs sensibles (salario).

---

## 7. Validaciones de Dominio

| Regla | Resultado |
|-------|-----------|
| `age` ∈ [18, 70] | True — mín 19, máx 60 |
| `tenure` ≥ 0 | True |
| `attrition` ∈ {Yes, No} | ['No', 'Yes'] |
| `overtime` ∈ {Yes, No} | ['No', 'Yes'] |
| `satisfaction_score` ∈ [1,4] | [1.0, 2.0, 3.0, 4.0] |
| `performance_score` ∈ [1,4] | [1.0, 2.0, 3.0, 4.0] |

---

## 8. Archivos Generados

- `data/processed/employees_clean.csv` — dedup + tipos corregidos + dept normalizado, nulls preservados.
- `data/processed/employees_clean_imputed.csv` — idem + imputación mediana para dashboard.
- Este reporte: `docs/data_quality_report.md`

---

## 9. Recomendaciones de Gobierno de Datos

1. Validar `department` contra catálogo maestro (evitar free-text).
2. Forzar `salary` numérico en origen (sin formato local).
3. Constraint UNIQUE sobre `employee_id`.
4. Monitorear tasa de no-respuesta en encuestas de satisfacción.
