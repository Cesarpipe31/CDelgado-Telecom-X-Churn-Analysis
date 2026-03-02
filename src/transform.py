import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Limpieza y estandarización del dataset."""
    # Estandarizar nombres de columnas
    df = df.copy()
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace(".", "_", regex=False)
    )

    # Limpiar strings
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip().str.lower()

    # Cargos total a numérico (si aplica)
    if "charges_total" in df.columns:
        df["charges_total"] = pd.to_numeric(df["charges_total"], errors="coerce").fillna(0)

    # SeniorCitizen: 0/1 -> no/yes (si aplica)
    if "seniorcitizen" in df.columns:
        # a veces viene como int, a veces como string; lo llevamos a int primero
        df["seniorcitizen"] = pd.to_numeric(df["seniorcitizen"], errors="coerce").fillna(0).astype(int)
        df["seniorcitizen"] = df["seniorcitizen"].map({0: "no", 1: "yes"})

    # Normalizar "no internet service" / "no phone service"
    for col in [
        "onlinesecurity", "onlinebackup", "deviceprotection",
        "techsupport", "streamingtv", "streamingmovies"
    ]:
        if col in df.columns:
            df[col] = df[col].replace({"no internet service": "no"})

    if "multiplelines" in df.columns:
        df["multiplelines"] = df["multiplelines"].replace({"no phone service": "no"})

    # Duplicados
    df = df.drop_duplicates()

    return df
