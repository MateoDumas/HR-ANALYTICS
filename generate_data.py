"""
HR Analytics & Employee Attrition - Data Generator
Genera 6 datasets sintéticos realistas con patrones intencionales para análisis.
"""
import numpy as np
import pandas as pd
import random

np.random.seed(42)
random.seed(42)

N = 1470  # tamaño clásico IBM HR dataset + realista

departments = ["Sales", "Research & Development", "Human Resources", "Finance", "Marketing", "Operations"]
dept_weights = [0.32, 0.28, 0.06, 0.10, 0.12, 0.12]

roles_by_dept = {
    "Sales": ["Sales Executive", "Sales Representative", "Sales Manager"],
    "Research & Development": ["Research Scientist", "Laboratory Technician", "Research Director", "Software Engineer"],
    "Human Resources": ["HR Specialist", "HR Manager"],
    "Finance": ["Financial Analyst", "Finance Manager", "Accountant"],
    "Marketing": ["Marketing Specialist", "Marketing Manager", "Content Strategist"],
    "Operations": ["Operations Analyst", "Operations Manager", "Supply Chain Specialist"]
}

# Generación base
employee_ids = [f"EMP{10000+i}" for i in range(N)]
departments_col = np.random.choice(departments, size=N, p=dept_weights)
job_roles = []
for d in departments_col:
    roles = roles_by_dept[d]
    # ponderar roles junior vs senior
    job_roles.append(np.random.choice(roles))

ages = np.clip(np.random.normal(36, 9, N).astype(int), 19, 60)
genders = np.random.choice(["Male", "Female"], size=N, p=[0.6, 0.4])
marital = np.random.choice(["Single", "Married", "Divorced"], size=N, p=[0.32, 0.48, 0.20])
education = np.random.choice([1,2,3,4,5], size=N, p=[0.05, 0.15, 0.40, 0.30, 0.10])  # 1-5

# Tenure (years at company) - exponencial con cola
tenure = np.clip(np.random.exponential(3.5, N).round(1), 0, 40)
# algunos con 0 tenure (recién ingresados)
tenure[np.random.choice(N, 30, replace=False)] = np.round(np.random.uniform(0, 0.5, 30), 1)

# Salario - depende de rol, tenure, departamento, educación
base_salary = {
    "Sales Executive": 65000, "Sales Representative": 42000, "Sales Manager": 95000,
    "Research Scientist": 72000, "Laboratory Technician": 38000, "Research Director": 140000, "Software Engineer": 85000,
    "HR Specialist": 48000, "HR Manager": 78000,
    "Financial Analyst": 68000, "Finance Manager": 105000, "Accountant": 55000,
    "Marketing Specialist": 52000, "Marketing Manager": 88000, "Content Strategist": 50000,
    "Operations Analyst": 58000, "Operations Manager": 92000, "Supply Chain Specialist": 54000
}
salaries = []
for i, role in enumerate(job_roles):
    base = base_salary[role]
    # variación por tenure, education, noise
    sal = base + tenure[i]*1200 + (education[i]-3)*3000 + np.random.normal(0, 8000)
    sal = max(28000, sal)
    salaries.append(int(round(sal, -2)))  # redondear a centenas

# Introducir outliers salariales intencionales
outlier_idx = np.random.choice(N, 8, replace=False)
for idx in outlier_idx[:4]:
    salaries[idx] = int(salaries[idx] * 2.2)  # muy alto
for idx in outlier_idx[4:]:
    salaries[idx] = int(salaries[idx] * 0.55)  # muy bajo

# Overtime
overtime = np.random.choice(["Yes", "No"], size=N, p=[0.28, 0.72])

# Satisfaction 1-4
satisfaction = np.random.choice([1,2,3,4], size=N, p=[0.12, 0.22, 0.38, 0.28])

# Performance 1-4
performance = np.random.choice([1,2,3,4], size=N, p=[0.05, 0.15, 0.55, 0.25])

# Absences (días al año)
absences = np.random.poisson(5, N) + np.random.binomial(2, 0.1, N)*10
absences = np.clip(absences, 0, 30)

# Promotions (conteo)
promotions = np.random.poisson(0.6, N)
promotions = np.clip(promotions, 0, 5)
# tenure bajo no puede tener muchas promociones
promotions = np.where(tenure < 2, np.minimum(promotions, 1), promotions)

# Attrition lógica realista (no determinística)
# Factores que aumentan prob: bajo satisfaction, overtime Yes, baja tenure, bajo salario relativo, bajo performance extremo, muchas absences
attrition = []
for i in range(N):
    p = 0.08  # base
    if satisfaction[i] == 1: p += 0.22
    elif satisfaction[i] == 2: p += 0.10
    if overtime[i] == "Yes": p += 0.10
    if tenure[i] < 2: p += 0.12
    elif tenure[i] < 3: p += 0.05
    if salaries[i] < 45000: p += 0.06
    if absences[i] > 12: p += 0.07
    if job_roles[i] in ["Sales Representative", "Laboratory Technician", "HR Specialist"]: p += 0.04
    if departments_col[i] == "Sales": p += 0.03
    if promotions[i] == 0 and tenure[i] > 4: p += 0.05  # estancamiento
    if performance[i] == 1: p += 0.08
    if age := ages[i]:
        if ages[i] < 25: p += 0.04
    p = min(p, 0.65)
    attrition.append(np.random.choice(["Yes", "No"], p=[p, 1-p]))

hire_dates = pd.to_datetime("2025-12-31") - pd.to_timedelta((tenure*365).astype(int), unit="D") - pd.to_timedelta(np.random.randint(0, 180, N), unit="D")
hire_dates = pd.DatetimeIndex(hire_dates)

# --- Construir DataFrames ---

# 1. employees.csv - tabla principal
employees = pd.DataFrame({
    "employee_id": employee_ids,
    "department": departments_col,
    "job_role": job_roles,
    "age": ages,
    "gender": genders,
    "marital_status": marital,
    "education_level": education,
    "hire_date": hire_dates.strftime("%Y-%m-%d"),
    "tenure": tenure,
    "salary": salaries,
    "overtime": overtime,
    "attrition": attrition,
    "tenure_years": tenure,  # alias requerido en spec
})

# Introducir inconsistencias intencionales para Data Quality
# 1) Nombres de departamento inconsistentes
inconsistent_idx = np.random.choice(N, 18, replace=False)
for idx in inconsistent_idx[:6]:
    employees.loc[idx, "department"] = "sales"  # minúscula
for idx in inconsistent_idx[6:12]:
    employees.loc[idx, "department"] = "Research and Development"  # sin &
for idx in inconsistent_idx[12:]:
    employees.loc[idx, "department"] = " HR"  # con espacio

# 2) Tipos incorrectos: algunos salarios como string con coma
# Convertir columna a object para permitir strings
employees["salary"] = employees["salary"].astype(object)
str_salary_idx = np.random.choice(N, 10, replace=False)
for idx in str_salary_idx:
    employees.loc[idx, "salary"] = f"{salaries[idx]:,}"  # string

# 3) Duplicados intencionales (5 filas duplicadas)
dup_rows = employees.sample(5, random_state=99)
employees = pd.concat([employees, dup_rows], ignore_index=True)

# 4) Nulls intencionales
null_idx = np.random.choice(employees.index, 25, replace=False)
for idx in null_idx[:10]:
    employees.loc[idx, "satisfaction_score"] = np.nan  # no existe aún, se crea abajo
for idx in null_idx[10:18]:
    employees.loc[idx, "performance_score"] = np.nan
for idx in null_idx[18:]:
    employees.loc[idx, "salary"] = np.nan

# Agregar columnas que faltan pero estaban en spec original - las unimos luego
# Por ahora employees tiene lo core, agregamos satisfaction y performance aquí también para EDA simple
# Pero también generamos archivos separados que reflejan fuentes distintas

# Necesitamos crear satisfaction/performance/attendance etc como archivos separados
# Generamos arrays completos y luego asignamos al employees con joins
satisfaction_full = satisfaction.copy().astype(float)
performance_full = performance.copy().astype(float)

# Asignar a employees (con nulls ya introducidos)
# Usamos loc para no sobrescribir nulls introducidos
employees["satisfaction_score"] = np.nan
employees["performance_score"] = np.nan
employees["absences"] = np.nan
employees["promotions"] = np.nan

# Para filas originales (sin duplicados), asignar valores
# Mapear por posición original antes de duplicar - más simple: asignar secuencialmente
# Creamos mapeo employee_id -> valores (último índice gana para duplicados)
val_map = {}
for i, eid in enumerate(employee_ids):
    val_map[eid] = (satisfaction_full[i], performance_full[i], absences[i], promotions[i])

for idx, row in employees.iterrows():
    eid = row["employee_id"]
    if eid in val_map:
        s, p, a, pr = val_map[eid]
        # solo asignar si es NaN (respetar nulls intencionales donde ya hay NaN)
        # Pero nulls intencionales ya dejaron NaN, no sobrescribir esos
        # Detectamos si ya es NaN por null intencional: si índice está en null_idx y columna ya es NaN, skip
        if pd.isna(employees.loc[idx, "satisfaction_score"]):
            # si el índice está en null_idx y era null intencional, mantener NaN con prob 0.6
            if idx in null_idx[:10]:
                pass  # mantener null
            else:
                employees.loc[idx, "satisfaction_score"] = s
        # para filas que no estaban en null set, asignar si aún NaN
        if pd.isna(employees.loc[idx, "satisfaction_score"]) and idx not in null_idx[:10]:
            employees.loc[idx, "satisfaction_score"] = s

        if pd.isna(employees.loc[idx, "performance_score"]):
            if idx in null_idx[10:18]:
                pass
            else:
                employees.loc[idx, "performance_score"] = p
        if pd.isna(employees.loc[idx, "performance_score"]) and idx not in null_idx[10:18]:
            employees.loc[idx, "performance_score"] = p

        if pd.isna(employees.loc[idx, "absences"]):
            employees.loc[idx, "absences"] = a
        if pd.isna(employees.loc[idx, "promotions"]):
            employees.loc[idx, "promotions"] = pr

# Asegurar que filas con NaN intencional pero que fueron rellenadas arriba, corregir
# (simplificar: re-aplicar nulls)
for idx in null_idx[:10]:
    employees.loc[idx, "satisfaction_score"] = np.nan
for idx in null_idx[10:18]:
    employees.loc[idx, "performance_score"] = np.nan
for idx in null_idx[18:]:
    employees.loc[idx, "salary"] = np.nan

# Guardar employees.csv
import os
base = r"C:\Users\mateo\Documents\HR ANALYTICS"
os.makedirs(os.path.join(base, "data"), exist_ok=True)
os.makedirs(os.path.join(base, "data/raw"), exist_ok=True)
os.makedirs(os.path.join(base, "data/processed"), exist_ok=True)

employees.to_csv(os.path.join(base, "data/raw/employees.csv"), index=False)
print(f"employees.csv: {employees.shape} - guardado")

# 2. performance.csv
perf_review_dates = pd.DatetimeIndex(pd.to_datetime("2024-01-01") + pd.to_timedelta(np.random.randint(0, 365, len(employees)), unit="D"))
performance_df = pd.DataFrame({
    "employee_id": employees["employee_id"],
    "review_date": perf_review_dates.strftime("%Y-%m-%d"),
    "performance_score": employees["performance_score"],
    "manager_rating": np.random.choice([1,2,3,4,5], size=len(employees), p=[0.03, 0.10, 0.35, 0.38, 0.14]),
    "goals_achieved_pct": np.clip(np.random.normal(78, 15, len(employees)), 20, 100).round(1),
})
performance_df.to_csv(os.path.join(base, "data/raw/performance.csv"), index=False)
print(f"performance.csv: {performance_df.shape}")

# 3. salaries.csv
salary_effective_dates = pd.DatetimeIndex(pd.to_datetime("2023-01-01") + pd.to_timedelta(np.random.randint(0, 700, len(employees)), unit="D"))
salaries_df = pd.DataFrame({
    "employee_id": employees["employee_id"],
    "salary": employees["salary"],
    "effective_date": salary_effective_dates.strftime("%Y-%m-%d"),
    "pay_grade": pd.cut(pd.to_numeric(employees["salary"], errors="coerce").fillna(60000), bins=[0,40000,60000,85000,120000,500000], labels=["G1","G2","G3","G4","G5"]),
    "bonus_pct": np.clip(np.random.normal(8, 4, len(employees)), 0, 25).round(1),
})
salaries_df.to_csv(os.path.join(base, "data/raw/salaries.csv"), index=False)
print(f"salaries.csv: {salaries_df.shape}")

# 4. attendance.csv
attendance_df = pd.DataFrame({
    "employee_id": employees["employee_id"],
    "year": 2024,
    "absences": employees["absences"],
    "late_arrivals": np.random.poisson(3, len(employees)),
    "remote_days_pct": np.clip(np.random.normal(35, 20, len(employees)), 0, 100).round(1),
})
attendance_df.to_csv(os.path.join(base, "data/raw/attendance.csv"), index=False)
print(f"attendance.csv: {attendance_df.shape}")

# 5. promotions.csv (histórico - una fila por promoción, no todos tienen)
promo_rows = []
for idx, row in employees.drop_duplicates("employee_id").iterrows():
    n_promos = int(row["promotions"]) if pd.notna(row["promotions"]) else 0
    for p in range(n_promos):
        promo_rows.append({
            "employee_id": row["employee_id"],
            "promotion_date": (pd.to_datetime(row["hire_date"]) + pd.to_timedelta(np.random.randint(400, int(max(500, row["tenure"]*365))), unit="D")).strftime("%Y-%m-%d"),
            "old_role": row["job_role"],
            "new_role": row["job_role"],  # simplificado
            "promotion_number": p+1,
        })
# si no hay promos, igual dejar archivo con header
promotions_df = pd.DataFrame(promo_rows) if promo_rows else pd.DataFrame(columns=["employee_id","promotion_date","old_role","new_role","promotion_number"])
# Agregar algunas filas con employee_id inexistente para testear quality (opcional)
promotions_df.to_csv(os.path.join(base, "data/raw/promotions.csv"), index=False)
print(f"promotions.csv: {promotions_df.shape}")

# 6. employee_satisfaction.csv
_survey_dates = pd.DatetimeIndex(pd.to_datetime("2024-06-01") + pd.to_timedelta(np.random.randint(0, 180, len(employees)), unit="D"))
satisfaction_df = pd.DataFrame({
    "employee_id": employees["employee_id"],
    "survey_date": _survey_dates.strftime("%Y-%m-%d"),
    "satisfaction_score": employees["satisfaction_score"],
    "work_life_balance": np.random.choice([1,2,3,4], size=len(employees), p=[0.10, 0.20, 0.40, 0.30]),
    "environment_satisfaction": np.random.choice([1,2,3,4], size=len(employees), p=[0.08, 0.18, 0.42, 0.32]),
    "relationship_satisfaction": np.random.choice([1,2,3,4], size=len(employees), p=[0.07, 0.15, 0.45, 0.33]),
})
satisfaction_df.to_csv(os.path.join(base, "data/raw/employee_satisfaction.csv"), index=False)
print(f"employee_satisfaction.csv: {satisfaction_df.shape}")

print("Done - todos los datasets generados en data/raw/")
print(employees.head(3).to_string())
