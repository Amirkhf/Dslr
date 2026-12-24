import sys
import pandas as pd


def write_features(df: pd.DataFrame) -> None:
    colonnes = "   ".join(df.columns)
    true_colonnes = colonnes.replace("Index   ", "        ")
    print(true_colonnes)


def error(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(1)


def load_file(file: str) -> pd.DataFrame:
    try:
        df = pd.read_csv(file)
    except (FileNotFoundError, PermissionError,
            IsADirectoryError, UnicodeDecodeError):
        error("error lors de l'ouverture du fichier")
    return (df)


def clean_data_frame(df: pd.DataFrame) -> pd.DataFrame:
    df = df.select_dtypes(exclude=["object", "string"])
    df = df.drop(columns=["Index"])
    return (df)