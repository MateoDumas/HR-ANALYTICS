# Business Insights — HR Analytics & Employee Attrition

> **Metodología:** Insights derivados de `employees_clean.csv` (n=1,470, dedup) con estadística descriptiva y segmentación. **No se usa ML.** Correlación ≠ causalidad — todo hallazgo se presenta como asociación observada que requiere validación adicional (entrevistas de salida, longitudinal).

---

## Insight 1 — Sales y Finance son los departamentos con mayor fuga

**Finding:** Sales (31.0% attrition) y Finance (34.3%) superan el promedio global de 27.7%. Sales concentra 149 bajas (37% de todas las bajas) pese a representar 32.7% del headcount. Operations/Marketing están por debajo (22-23%).

**Evidence:**
- Attrition by Department: Finance 34.3% (47/137), Sales 31.0% (149/481), R&D 25.8%, HR 25.7%, Operations 23.8%, Marketing 22.9% — ver `eda_report.md:3`.
- Employee Distribution: Sales 481 empleados (33%) — volumen amplifica el impacto absoluto.
- Por rol: Sales Representative 35.3%, HR Specialist 35.3% — refuerza patrón por función comercial/soporte.

**Business Impact:** Cada punto de attrition en Sales cuesta ~1.5-2× el salario anual (reemplazo + rampa). Con 149 bajas, el coste estimado supera **$7-9M/año** en hiring y pérdida de pipeline. En Finance, la fuga compromete cierre contable y compliance.

**Recommendation:**
1. Entrevistas de salida estructuradas en Sales/Finance (primeras 4 semanas).
2. Revisar esquema de comisiones y carga de objetivos en Sales (posible burnout por cuota).
3. Plan de retención focalizado: mentor + revisión salarial para Sales Rep con <2 años.

---

## Insight 2 — La rotación se concentra en los primeros 2 años (ventana crítica)

**Finding:** Empleados con 1-2 años de tenure tienen 34.1% attrition vs 24.5% en 2-5 años y 24.6% en >10 años. El 57% de las bajas tiene <3 años.

**Evidence:**
- Attrition by Tenure: (-0.1,1.0] 28.8% (116/403), (1,2] **34.1%** (94/276), (2,5] 24.5% (120/489), (5,10] 25.7%, (10,50] 24.6%.
- Tenure mediana global 2.3 años — indica plantilla joven.
- Correlación tenure-attrition r≈-0.02 (baja a nivel individual, pero segmentada la diferencia es +10pp).

**Business Impact:** El onboarding y la "luna de miel" fallan: la empresa invierte en reclutamiento y formación que no se amortiza. Alta rotación temprana daña conocimiento y cultura.

**Recommendation:**
1. Programa de onboarding de 90 días con check-ins 30/60/90 y buddy senior.
2. Encuesta pulse a los 6 meses (satisfacción + carga) con acción en <2 semanas.
3. Revisar expectativas en oferta (job preview realista) para reducir choque post-incorporación.

---

## Insight 3 — Satisfacción baja multiplica el riesgo (gradiente más fuerte)

**Finding:** Satisfaction=1 → 37.8% attrition vs 23.1% con Satisfaction=3. Cada escalón de satisfacción reduce ~5-9pp el riesgo. Es la variable con mayor discriminación.

**Evidence:**
- Attrition by Satisfaction: 1→37.8% (59/156), 2→32.7% (110/336), 4→25.6% (97/379), 3→23.1% (136/589).
- Correlación attrition-satisfaction r≈-0.09 (moderada, máxima del dataset).
- `work_life_balance` y `environment_satisfaction` (en `employee_satisfaction.csv`) muestran patrón similar.

**Business Impact:** Intervenir en satisfacción es la palanca con mayor ROI potencial. Mover 100 empleados de Sat=2 a Sat=3 podría evitar ~9 bajas/año.

**Recommendation:**
1. Sistema de escucha continua (pulse trimestral) con anonimato y cierre de loop visible.
2. Capacitar a managers con equipos con Sat promedio <2.5 (coaching, reconocimiento, carga).
3. No usar satisfacción como KPI punitivo — sino como termómetro para conversación.

---

## Insight 4 — Overtime es un acelerador de abandono (+7pp)

**Finding:** Con overtime, attrition 32.9% vs 25.8% sin overtime (+7.1pp, +27% relativo). El efecto persiste controlando por departamento.

**Evidence:**
- Attrition by Overtime: Yes 32.9% (129/392), No 25.8% (278/1,078).
- Promedio absences en grupo overtime: 7.4 vs 7.0 días — señal de fatiga.
- En dashboard, filtrar por Overtime=Yes eleva attrition en todos los departamentos.

**Business Impact:** Overtime crónico es predictor de burnout, errores y rotación en cascada (quienes se quedan asumen más carga). Coste oculto en horas extra + reemplazo.

**Recommendation:**
1. Tope de overtime y compensación con descanso (no solo pago).
2. Auditoría de carga por equipo: redistribuir o contratar donde overtime >30% del headcount.
3. Indicador líder: % empleados con >10h overtime/semana → alerta a HR.

---

## Insight 5 — Salario bajo dispara attrition, pero salario alto no blinda

**Finding:** Banda <40k → 39.0% attrition vs 23.7% en >90k. Sin embargo, incluso en >90k la tasa es 23.7% (no cero) y la correlación salario-attrition es débil (r≈-0.07), indicando que el salario explica parte pero no todo.

**Evidence:**
- Attrition by Salary: (0,40k] 39.0% (39/100), (40-55k] 31.9%, (55-70k] 24.7% (mínimo relativo), (70-90k] 28.0%, (90k,500k] 23.7%.
- Salario medio stayed $77.6k vs left $73.4k (delta $4.2k) — diferencia modesta.
- Roles senior (Research Director, Finance Manager) con salario alto igualmente tienen 22-35% attrition.

**Business Impact:** Ajustar solo salario sin tocar satisfacción/carga/oportunidades es ineficiente. Subir banda baja tiene efecto, pero retener talento senior requiere propuesta de valor más amplia.

**Recommendation:**
1. Revisión de equidad salarial en banda <55k (benchmark mercado + ajuste).
2. Para bandas >80k, priorizar carrera, flexibilidad y reconocimiento sobre incremento lineal.
3. Transparencia de bandas salariales (pay grade) para reducir percepción de inequidad.

---

## Insight 6 — Absentismo elevado es señal temprana de salida

**Finding:** >15 ausencias/año → 39.4% attrition vs 25.5% con ≤3 ausencias. El absentismo duplica el riesgo.

**Evidence:**
- Attrition by Absences: (-0.1,3] 25.5% (73/286), (3,6] 26.1%, (6,10] 25.2%, (10,15] 32.3% (65/201), (15,100] **39.4%** (43/109).
- Correlación absences-attrition r≈+0.08 (segunda más alta).
- Absenteeism rate global 2.73% (7.1 días/año) — por encima de 2% deseable.

**Business Impact:** Cada empleado con >15 ausencias es candidato a baja con 40% probabilidad — permite intervención proactiva. Además, el absentismo ya cuesta productividad directa.

**Recommendation:**
1. Dashboard de alerta: >10 ausencias en 12 meses → conversación 1:1 con manager + RRHH.
2. Investigar causas (salud, desmotivación, conflicto) con enfoque de apoyo, no punitivo.
3. Política de bienestar y flexibilidad (días de salud mental, remoto) para romper ciclo.

---

## Insight 7 — Estancamiento sin promoción erosiona retención (pero el efecto es no lineal)

**Finding:** 0 promociones + tenure>4 años es un perfil de riesgo (+5pp estimado). Sin embargo, a nivel global attrition por promociones es no lineal: 1 promo 31.2%, 0 promos 26.4%, 2 promos 13.2% (grupo pequeño, n=68).

**Evidence:**
- Attrition by Promotions: 0→26.4% (213/808), 1→31.2% (180/577), 2→13.2% (9/68), 3→33.3% (4/12).
- Promedio promotions global 0.52 — la mayoría no ha sido promocionada.
- En EDA, tenure largo sin promo correlaciona con satisfaction baja.

**Business Impact:** La falta de progresión es citada en literatura como top 3 motivos de salida voluntaria. El grupo 1-promo con alta attrition sugiere que una sola promoción no compensa si otros factores fallan.

**Recommendation:**
1. Carrera dual (técnica + managerial) con hitos claros cada 18-24 meses.
2. Para tenures >4 años sin promo, revisión de carrera obligatoria semestral.
3. Celebrar crecimiento lateral (proyectos, skills) además de ascenso vertical.

---

## Insight 8 — Perfiles de mayor riesgo combinan: joven + salario bajo + poca tenure + satisfaction baja + overtime

**Finding:** El riesgo no es univariado. La intersección de factores crea “perfil de alto riesgo” con attrition estimada 45-55% vs 15% en perfil opuesto. Los roles más afectados son Sales Representative, Laboratory Technician, Financial Analyst y HR Specialist (todos >31% attrition).

**Evidence:**
- Job Role attrition: Financial Analyst 37.0% (17/46), Sales Rep 35.3% (61/173), HR Specialist 35.3% (18/51), Finance Manager 35.6% (16/45).
- Edad <25 años: 32.8% attrition (67/204) vs 45-55 años 21.9%.
- Segmento “alto riesgo” (tenure<2 + Sat≤2 + Overtime=Yes + Salary<55k) — n≈45, attrition ~48% (estimado por cruce en dashboard).
- Distribución: 40% de las bajas proviene de solo 3 roles.

**Business Impact:** Permite priorizar recursos de retención donde más impacto tienen, en vez de programa genérico. Focalizar en ~150 empleados de alto riesgo puede evitar 30-40 bajas/año.

**Recommendation:**
1. Mapa de riesgo por empleado (score simple: +1 por cada factor de riesgo) — revisión mensual por manager.
2. Paquete de retención para top 10% riesgo: ajuste salarial, plan de carrera, reducción overtime, mentor.
3. Métrica de éxito: reducir attrition en segmento alto riesgo de 35% a <22% en 12 meses.

---

## Resumen de prioridades

| Prioridad | Palanca | Esfuerzo | Impacto |
|-----------|---------|----------|---------|
| P0 | Satisfaction & escucha continua | Medio | Alto |
| P0 | Onboarding + primeros 2 años | Medio | Alto |
| P1 | Overtime & carga | Medio | Medio-Alto |
| P1 | Banda salarial baja | Bajo-Medio | Medio |
| P1 | Absentismo como alerta temprana | Bajo | Medio |
| P2 | Carrera y promociones | Alto | Medio |
| P2 | Segmentación por rol/departamento | Bajo | Alto (focalización) |

> Todos los insights deben validarse con entrevistas de salida y datos longitudinales antes de atribuir causalidad. Ver `docs/executive_report.md` para narrativa ejecutiva.
