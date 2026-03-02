# 📊 CDelgado-Telecom-X-Churn-Analysis

Proyecto de **Análisis Exploratorio de Datos (EDA)** y preparación de datos para **predicción de evasión de clientes (Churn)** en **Telecom X**.

---

## 🎯 Objetivo

Telecom X enfrenta una alta tasa de cancelación de clientes (Churn). Este proyecto busca:

- Extraer datos desde una fuente JSON (API/archivo)
- Aplicar un flujo ETL (limpieza, transformación y preparación)
- Realizar EDA con visualizaciones
- Generar insights y recomendaciones para reducir churn
- Dejar el dataset listo para modelado predictivo

---

## 📂 Estructura

```
CDelgado-Telecom-X-Churn-Analysis/
├── data/
│   ├── raw/                 # datos crudos (no se versionan)
│   └── processed/           # datos limpios (no se versionan)
├── notebooks/
│   └── 01_eda_telecom_x.ipynb
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── features.py
│   └── analysis.py
├── reports/
│   ├── figures/
│   └── informe_final.md
├── main.py
├── requirements.txt
└── .gitignore
```

---

## 🛠 Requisitos

- Python 3.10+ (recomendado)
- pip

---

## 📦 Instalación

```bash
git clone https://github.com/TU_USUARIO/CDelgado-Telecom-X-Churn-Analysis.git
cd CDelgado-Telecom-X-Churn-Analysis
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

---

## 🚀 Ejecución

### Opción A: Script
```bash
python main.py
```

### Opción B: Notebook
```bash
jupyter notebook
```
Abrir: `notebooks/01_eda_telecom_x.ipynb`

---

## 📌 Notas

- Por defecto, `data/raw` y `data/processed` están ignoradas por Git (ver `.gitignore`).
- Si necesitas versionar un dataset pequeño, ajusta el `.gitignore` o usa Git LFS.

---

## ✍️ Autor

CDelgado
