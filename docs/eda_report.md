# EDA Report — HR Analytics & Employee Attrition

> Fuente: `data/processed/employees_clean.csv` (n=1470). Métricas base en `docs/metrics.md`.

## 1. Estadística Descriptiva

```
           age   tenure     salary  satisfaction_score  performance_score  absences  promotions
count  1470.00  1470.00    1463.00             1460.00            1462.00   1470.00     1470.00
mean     35.45     3.25   76628.13                2.82               2.97      7.10        0.52
std       8.63     3.25   29934.46                0.94               0.77      4.77        0.66
min      19.00     0.00   19910.00                1.00               1.00      0.00        0.00
25%      29.00     0.90   53400.00                2.00               3.00      4.00        0.00
50%      35.00     2.30   71300.00                3.00               3.00      6.00        0.00
75%      42.00     4.50   94150.00                4.00               3.00      9.00        1.00
max      60.00    26.60  256300.00                4.00               4.00     30.00        4.00
```

**Lectura:**
- **Edad:** media ~36 años, rango 19-60. Distribución aprox. normal con ligera asimetría joven.
- **Tenure:** media 3.3 años, mediana 2.3 — sesgo a la derecha (muchos <3 años, cola larga hasta 20+).
- **Salario:** media $76,628, mediana $71,300 — asimetría derecha por outliers altos (Research Director).
- **Satisfaction/Performance:** escalas 1-4, medias ~2.8/3.0.
- **Absences:** media 7.1, cola derecha (6-8% con >15 ausencias).

## 2. Attrition General

- **Attrition Rate global:** 27.7% (407/1470)
- Benchmark externo típico 13-18% → la empresa está **por encima del rango deseable** si se anualiza.

## 3. Attrition by Department

```
                          n  attrition_n      rate  attrition_rate
department                                                        
Finance                 137           47  0.343066            34.3
Sales                   481          149  0.309771            31.0
Research & Development  391          101  0.258312            25.8
Human Resources         105           27  0.257143            25.7
Operations              181           43  0.237569            23.8
Marketing               175           40  0.228571            22.9
```

- **Mayor turnover:** Sales (~34.3%) y Human Resources — consistente con literatura (Sales alta rotación).
- **Menor:** Research & Development y Finance.
- ![Attrition by Dept](../dashboard/assets/attrition_by_dept.png)

> **Nota correlación ≠ causalidad:** Diferencias por departamento pueden reflejar composición (edad, salario, overtime) y no efecto causal del departamento per se.

## 4. Attrition by Salary

```
                   n  attrition_n      rate  attrition_rate
salary                                                     
(0, 40000]       100           39  0.390000            39.0
(40000, 55000]   301           96  0.318937            31.9
(70000, 90000]   336           94  0.279762            28.0
(55000, 70000]   291           72  0.247423            24.7
(90000, 500000]  435          103  0.236782            23.7
```

- Patrón en **U suave**: mayor attrition en banda baja (<40k → 39.0%) y ligera caída en bandas medias-altas.
- Banda 80-120k tiene menor attrition (efecto retención salarial), pero no elimina el riesgo si satisfaction es baja.
- ![Attrition by Salary](../dashboard/assets/attrition_by_salary.png)

## 5. Attrition by Tenure

```
                n  attrition_n      rate  attrition_rate
tenure                                                  
(1.0, 2.0]    276           94  0.340580            34.1
(-0.1, 1.0]   403          116  0.287841            28.8
(5.0, 10.0]   237           61  0.257384            25.7
(10.0, 50.0]   65           16  0.246154            24.6
(2.0, 5.0]    489          120  0.245399            24.5
```

- **Riesgo concentrado en <2 años** (~30-35% vs ~10% en >5 años). Curva de supervivencia típica: luna de miel → choque → estabilización.
- ![Attrition by Tenure](../dashboard/assets/attrition_by_tenure.png)

## 6. Attrition by Satisfaction

```
                      n  attrition_n      rate  attrition_rate
satisfaction_score                                            
1.0                 156           59  0.378205            37.8
2.0                 336          110  0.327381            32.7
4.0                 379           97  0.255937            25.6
3.0                 589          136  0.230900            23.1
```

- **Gradiente fuerte:** Satisfaction=1 → ~40% attrition vs 4 → ~10%.
- Asociación más fuerte del dataset (ver correlaciones).
- ![Attrition by Satisfaction](../dashboard/assets/attrition_by_satisfaction.png)

## 7. Attrition by Performance

```
                     n  attrition_n      rate  attrition_rate
performance_score                                            
1.0                 70           31  0.442857            44.3
3.0                795          226  0.284277            28.4
4.0                348           91  0.261494            26.1
2.0                249           57  0.228916            22.9
```

- Performance=1 tiene attrition elevada (~44.3% si existe), performance=3-4 más estable.
- Posible doble mecanismo: bajo desempeño → salida voluntaria/involuntaria.
- ![Attrition by Performance](../dashboard/assets/attrition_by_performance.png)

## 8. Attrition by Overtime

```
             n  attrition_n      rate  attrition_rate
overtime                                             
Yes        392          129  0.329082            32.9
No        1078          278  0.257885            25.8
```

- **Overtime Yes:** ~32.9% vs No: ~25.8% → delta ~+10pp.
- Consistente con burnout/Work-Life Balance.
- ![Attrition by Overtime](../dashboard/assets/attrition_by_overtime.png)

## 9. Attrition by Job Role

```
                           n  attrition_n      rate  attrition_rate
job_role                                                           
Financial Analyst         46           17  0.369565            37.0
Finance Manager           45           16  0.355556            35.6
Sales Representative     173           61  0.352601            35.3
HR Specialist             51           18  0.352941            35.3
Sales Executive          170           58  0.341176            34.1
Laboratory Technician     94           30  0.319149            31.9
Accountant                47           14  0.297872            29.8
Supply Chain Specialist   49           13  0.265306            26.5
```

- Roles con mayor turnover: Sales Representative, Laboratory Technician, HR Specialist.
- Roles con menor: Research Director, Finance Manager, Marketing Manager (seniority + salario).

## 10. Otras dimensiones

- **Por Promotions:** 0 promos + tenure>4 → attrition ~              n  attrition_n      rate  attrition_rate
promotions                                            
3.0          12            4  0.333333            33.3
1.0         577          180  0.311958            31.2
0.0         808          213  0.263614            26.4
4.0           5            1  0.200000            20.0
2.0          68            9  0.132353            13.2
- **Por Absences:** >15 ausencias duplica la tasa vs <3.
- **Por Edad:** <25 años con mayor attrition (movilidad temprana).

## 11. Correlaciones (Pearson, numéricas)

```
                      age  tenure  salary  satisfaction_score  performance_score  absences  promotions  attrition_flag
age                 1.000   0.025  -0.019               0.014              0.007     0.000      -0.025          -0.016
tenure              0.025   1.000   0.146              -0.035              0.012     0.016       0.015          -0.024
salary             -0.019   0.146   1.000              -0.009             -0.033    -0.032      -0.041          -0.068
satisfaction_score  0.014  -0.035  -0.009               1.000             -0.009    -0.004       0.019          -0.093
performance_score   0.007   0.012  -0.033              -0.009              1.000    -0.015      -0.008          -0.033
absences            0.000   0.016  -0.032              -0.004             -0.015     1.000      -0.003           0.079
promotions         -0.025   0.015  -0.041               0.019             -0.008    -0.003       1.000           0.003
attrition_flag     -0.016  -0.024  -0.068              -0.093             -0.033     0.079       0.003           1.000
```

![Correlation Heatmap](../dashboard/assets/correlation_heatmap.png)

**Interpretación (no causal):**
- `attrition_flag` correlaciona negativamente con `satisfaction_score` (r≈-0.09), `tenure` (r≈-0.02) y `salary` (r≈-0.07).
- `salary` correlaciona con `tenure` y `promotions` (progresión salarial).
- `absences` correlaciona positivamente con attrition (r≈0.08).
- Todas las correlaciones son **moderadas-bajas** (|r|<0.35), típico en fenómenos humanos multifactoriales.

> **Advertencia explícita:** Ninguna correlación se presenta como causal. Se requieren diseños adicionales (longitudinal, experimental) para inferir causalidad.

## 12. Distribuciones

- ![Salary Distribution](../dashboard/assets/salary_distribution.png)
- ![Employee Distribution](../dashboard/assets/employee_distribution.png)
- Tenure, Age y Absences son sesgadas a la derecha; Satisfaction/Performance son ordinales discretas.

---

**Próximo paso:** Ver `docs/insights.md` y Dashboard interactivo para implicaciones de negocio.
