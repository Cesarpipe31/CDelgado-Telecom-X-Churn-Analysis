import pandas as pd

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """Crea variables derivadas útiles para análisis/modelado."""
    df = df.copy()

    # cargos_diarios desde charges_monthly
    if "charges_monthly" in df.columns:
        df["cargos_diarios"] = (pd.to_numeric(df["charges_monthly"], errors="coerce") / 30).round(2)

    # total_servicios: suma de servicios 'yes'
    servicios = [
        "phoneservice", "multiplelines",
        "onlinesecurity", "onlinebackup",
        "deviceprotection", "techsupport",
        "streamingtv", "streamingmovies"
    ]
    servicios_presentes = [c for c in servicios if c in df.columns]
    if servicios_presentes:
        df["total_servicios"] = df[servicios_presentes].apply(lambda x: (x == "yes").sum(), axis=1)

    return df
