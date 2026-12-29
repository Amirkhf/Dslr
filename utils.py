import sys
import pandas as pd


def error(message: str) -> None:
    """Affiche le message sur stderr et quitte avec le code 1."""
    print(message, file=sys.stderr)
    sys.exit(1)


def load_file(file: str) -> pd.DataFrame:
    """Charge un fichier CSV dans un DataFrame.
    Quitte le programme si le fichier est illisible.
    """
    try:
        df = pd.read_csv(file)
    except (FileNotFoundError, PermissionError,
            IsADirectoryError, UnicodeDecodeError):
        error("error lors de l'ouverture du fichier")
    return df


def clean_data_frame(df: pd.DataFrame) -> pd.DataFrame:
    """Garde uniquement les colonnes numériques, sans la colonne Index."""
    df = df.select_dtypes(exclude=["object", "string"])
    df = df.drop(columns=["Index"])
    return df


def clean_features(df: pd.DataFrame) -> list:
    """Convertit chaque colonne en liste, sans les valeurs manquantes."""
    list_features = []
    for name, features in df.items():
        new_features = []
        for value in features:
            if pd.notna(value):
                new_features.append(value)
        list_features.append(new_features)
    return list_features
