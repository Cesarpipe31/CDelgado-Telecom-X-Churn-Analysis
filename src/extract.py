import pandas as pd

URL = "https://raw.githubusercontent.com/ingridcristh/challenge2-data-science-LATAM/main/TelecomX_Data.json"

def extract_data(url: str = URL) -> pd.DataFrame:
    """Extrae datos desde URL JSON (GitHub raw) y los normaliza."""
    df_json = pd.read_json(url)
    # Normaliza estructura anidada
    df = pd.json_normalize(df_json.to_dict(orient="records"))
    return df
