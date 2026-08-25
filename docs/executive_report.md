# Informe Ejecutivo — HR Analytics & Employee Attrition
### Para Dirección de Recursos Humanos

**Fecha:** 31 de diciembre de 2025  
**Alcance:** 1,470 empleados (dataset `employees_clean.csv`, dedup). Periodo: trailing 12 meses.  
**Autores:** HR Analytics Team  
**Adjuntos:** Dashboard interactivo (`dashboard/index.html`), EDA (`docs/eda_report.md`), Insights (`docs/insights.md`), Data Quality (`docs/data_quality_report.md`)

---

## Resumen Ejecutivo (1 página)

**La empresa pierde 27.7% de su plantilla al año (407 bajas).** La tasa supera el benchmark saludable (15-20%) y cuesta ~$7-10M anuales en reemplazo, productividad y conocimiento. La rotación no es aleatoria: **se concentra en Sales/Finance, en los primeros 2 años, en empleados con baja satisfacción y con overtime crónico.**

No hay una sola causa. El riesgo es **multifactorial y segmentable**: salario bajo aumenta la probabilidad, pero salario alto no blinda si la satisfacción es baja y la carga es alta. El absentismo elevado (>15 días/año) es la señal temprana más accionable.

**Oportunidad:** Focalizar retención en ~150 empleados de alto riesgo y en los primeros 2 años puede evitar 30-50 bajas/año, con ROI positivo en <6 meses.

---

## 1. What is happening? (¿Qué está pasando?)

- **Attrition global 27.7%** — 1 de cada 3.6 empleados se va al año.
- **Perfil promedio de quien se va vs quien se queda:**

|  | Quedado (n=1,063) | Se fue (n=407) | Delta |
|--|--|--|--|
| Salario medio | $77,600 | $73,400 | -$4,200 |
| Tenure medio | 3.4 años | 2.9 años | -0.5 años |
| Satisfacción | 2.88/4 | 2.66/4 | -0.22 |
| Performance | 2.99/4 | 2.93/4 | -0.06 |
| Ausencias | 6.8 días | 7.9 días | +1.1 días |
| Overtime | 26% | 32% | +6pp |

- **KPIs contextuales:** Salario medio $76,628 (mediana $71,300), Tenure medio 3.25 años (mediana 2.3), Satisfacción 2.82/4, Absentismo 2.73% (7.1 días/año).

> La diferencia salarial es modesta; la diferencia en satisfacción y ausencias es más marcada — sugiere que el problema no es solo dinero.

---

## 2. Where is it happening? (¿Dónde ocurre?)

**Por departamento:**
- **Finance 34.3%** y **Sales 31.0%** lideran la fuga. Sales además es el mayor empleador (481 personas) → 149 bajas, 37% del total.
- Marketing (22.9%) y Operations (23.8%) son los más estables.
- R&D (25.8%) está en la media, pese a su peso estratégico.

**Por rol (top 5 riesgo):**
1. Financial Analyst 37.0% (17/46)
2. Finance Manager 35.6% (16/45)
3. Sales Representative 35.3% (61/173)
4. HR Specialist 35.3% (18/51)
5. Sales Executive 34.1% (58/170)

**Por geografía funcional:** La rotación es más alta en roles junior/comerciales y en funciones con alta presión por objetivos o cierres (Sales, Finance).

---

## 3. What patterns exist? (¿Qué patrones existen?)

### a) Tiempo — La ventana de los 2 primeros años
- **1-2 años: 34.1% attrition** vs 24.5% en 2-5 años. Más de la mitad de las bajas tienen <3 años.
- Patrón de “choque de realidad” tras onboarding. La mediana de tenure es solo 2.3 años — plantilla joven y en rotación.

### b) Satisfacción — Gradiente claro
- Sat=1 → 37.8% vs Sat=3 → 23.1%. Cada punto de satisfacción reduce ~7pp el riesgo.
- Es la variable con mayor poder discriminante (r≈-0.09, la más alta del dataset).

### c) Salario — Efecto en U suave
- <40k → 39.0% vs 55-70k → 24.7% (mínimo) vs >90k → 23.7%.
- Subir salario en banda baja ayuda; en banda alta el efecto se aplana — otros factores dominan.

### d) Carga — Overtime y absentismo
- Overtime Yes → 32.9% vs No → 25.8% (+7.1pp).
- >15 ausencias → 39.4% vs ≤3 → 25.5%. El absentismo es el mejor “early warning”.

### e) Carrera — Estancamiento
- Tenure >4 años sin promoción es perfil de riesgo. Promedio de promociones solo 0.52 — la mayoría no ha progresado.

### f) Correlaciones (con advertencia)
Todas las correlaciones con attrition son **moderadas/bajas** (|r| < 0.10):
- Satisfaction -0.09, Salary -0.07, Absences +0.08, Performance -0.03, Tenure -0.02.

> **Correlación ≠ causalidad.** Los patrones describen asociación observada. Para afirmar causalidad se necesita seguimiento longitudinal y entrevistas de salida. No inferir que “subir salario 10% causará -5pp attrition”.

---

## 4. What should management investigate? (¿Qué debe investigar Dirección?)

Priorizado por urgencia:

1. **Entrevistas de salida en Sales y Finance (30 días).** Preguntas abiertas sobre carga, manager, compensación y carrera. Objetivo: validar si el driver es cuota/comisiones, cierres, o liderazgo.
2. **Auditoría de carga y overtime por equipo.** Identificar equipos con >30% overtime crónico y redistribuir o contratar. Cruzar con satisfacción.
3. **Análisis de equidad salarial en banda <55k.** Benchmark externo + revisión de Pay Grade. ¿Hay empleados por debajo de mercado?
4. **Cohorte de recién incorporados (<2 años).** ¿Qué % recibe onboarding estructurado, mentor y feedback a 30/60/90 días? Medir NPS de onboarding.
5. **Absentismo como señal.** ¿Qué % de bajas tuvo >10 ausencias en los 6 meses previos? ¿Qué causas (salud, desmotivación)?
6. **Carrera y promociones.** ¿Cuántos empleados con >4 años sin promo tienen plan de desarrollo documentado?

---

## 5. What actions could be considered? (¿Qué acciones considerar?)

### P0 — Impacto alto, implementación <90 días

| Acción | Owner | Métrica éxito (12m) | Coste |
|--------|-------|---------------------|-------|
| **Onboarding 90 días** con buddy + check-ins 30/60/90 + encuesta a 6 meses | HR + Managers | Attrition 1-2 años: 34% → <24% | Bajo |
| **Escucha continua:** pulse trimestral anónimo + cierre de loop visible | HR | Sat media 2.82 → 3.10; participación >75% | Bajo |
| **Tope y compensación de overtime** (descanso, no solo pago) + alerta si >10h/sem | HR + Ops | % overtime crónico -50%; attrition overtime 32.9%→<26% | Medio |

### P1 — Impacto medio-alto, 3-6 meses

| Acción | Owner | Métrica éxito |
|--------|-------|---------------|
| **Ajuste banda <55k** a mercado (revisión de 100 casos críticos) | Comp & Ben | Attrition <40k: 39%→<28% |
| **Alerta absentismo:** >10 ausencias → 1:1 manager-HR con enfoque de apoyo | HR | Detección temprana 80% de casos pre-baja |
| **Paquete retención focalizado** para ~150 empleados alto riesgo (score ≥3 factores) | Managers | Attrition segmento alto riesgo 35%→<22% |

### P2 — Estructural, 6-12 meses

| Acción | Owner |
|--------|-------|
| Carrera dual (técnica/managerial) con hitos 18-24m + revisión semestral para tenure>4 sin promo | L&D + HR |
| Transparencia de bandas salariales y criterios de promoción | Comp & Ben |
| Capacitación managers con equipos Sat<2.5 (coaching, reconocimiento, gestión carga) | L&D |

**Estimación de impacto:** Evitar 40 bajas/año × $45k coste reemplazo medio = **$1.8M ahorro anual** + ganancia de productividad y continuidad.

---

## 6. Riesgos y limitaciones del análisis

- **Datos sintéticos pero realistas:** Patrones inyectados para ilustrar metodología; con datos reales, recalibrar umbrales.
- **No causal:** Hallazgos son asociativos. No prometer “si subimos salario X, bajará rotación Y”.
- **Nulls y calidad:** 0.5-0.7% nulls y 5 duplicados — corregidos y documentados en `data_quality_report.md`. Outliers salariales se mantuvieron por ser plausibles.
- **Sin segmentación geográfica/género profunda** en este corte — próximo análisis puede incluir.

---

## 7. Próximos pasos (30-60-90 días)

- **Día 30:** Dashboard vivo + entrevistas salida Sales/Finance + alerta absentismo.
- **Día 60:** Pulse trimestral 1 + revisión banda <55k + onboarding 90 días piloto.
- **Día 90:** Revisión de métricas, ajuste de acciones P0, plan P1.

---

**Anexo:** Dashboard interactivo (`dashboard/index.html`) permite filtrar por departamento, satisfacción, overtime y salario para explorar segmentos en vivo.

*Contacto: HR Analytics Team — datos en `data/processed/` y código en `notebooks/` y `*.py`.*
