# Informe Final — Telecom X (Churn)

## 1. Introducción
Telecom X enfrenta una alta tasa de evasión de clientes (Churn). El objetivo de este análisis fue identificar patrones y factores asociados a la cancelación para apoyar estrategias de retención y preparar datos para modelado predictivo.

## 2. Limpieza y Tratamiento de Datos (ETL)
- Extracción desde JSON (API/archivo) y normalización de estructuras anidadas.
- Estandarización de nombres y valores de texto (minúsculas, trim).
- Conversión de tipos (p. ej. `charges_total` a numérico) e imputación de nulos cuando aplica.
- Normalización de categorías como `no internet service` / `no phone service`.
- Eliminación de duplicados.

## 3. Análisis Exploratorio (EDA)
Se evaluó la distribución de churn y su comportamiento frente a variables categóricas (contrato, método de pago, servicios) y numéricas (antigüedad, cargos). Se utilizaron gráficos de barras y boxplots para comparar grupos.

## 4. Conclusiones e Insights
- Contratos mensuales suelen presentar mayor riesgo de churn.
- Menor antigüedad se asocia a mayor probabilidad de cancelación.
- Cargos mensuales altos y ausencia de servicios de valor (soporte/seguridad) tienden a relacionarse con churn.

## 5. Recomendaciones
- Incentivar migración de contrato mensual a anual.
- Estrategias de retención temprana (primeros 3–6 meses).
- Paquetes (bundles) con soporte técnico y seguridad online.
- Monitoreo proactivo de clientes de alto costo mensual.

---
**Autor:** CDelgado
