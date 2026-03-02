from src.extract import extract_data
from src.transform import clean_data
from src.features import create_features
from src.analysis import churn_distribution

def main() -> None:
    df = extract_data()
    df = clean_data(df)
    df = create_features(df)

    # Ejemplo: gráfico de churn (si existe columna churn)
    if "churn" in df.columns:
        churn_distribution(df, churn_col="churn")

    print("Dataset listo:", df.shape)
    print(df.head())

if __name__ == "__main__":
    main()
