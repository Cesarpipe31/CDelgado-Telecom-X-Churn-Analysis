import pandas as pd
import matplotlib.pyplot as plt

def churn_distribution(df: pd.DataFrame, churn_col: str = "churn") -> None:
    """Grafica la distribución porcentual de churn."""
    counts = df[churn_col].value_counts(normalize=True) * 100
    plt.figure()
    plt.bar(counts.index.astype(str), counts.values)
    plt.title("Distribución de Churn (%)")
    plt.xlabel("Churn")
    plt.ylabel("Porcentaje")
    plt.show()

def churn_by_category(df: pd.DataFrame, column: str, churn_col: str = "churn") -> None:
    """Grafica churn promedio por categoría (requiere churn binario 0/1 o yes/no)."""
    d = df.copy()
    # Si churn está en yes/no, mapear
    if d[churn_col].dtype == "object":
        d[churn_col] = d[churn_col].map({"yes": 1, "no": 0})
    rates = d.groupby(column)[churn_col].mean().sort_values(ascending=False) * 100
    plt.figure()
    plt.bar(rates.index.astype(str), rates.values)
    plt.title(f"Churn (%) por {column}")
    plt.ylabel("Porcentaje de churn")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()
