import sys
import pandas as pd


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
    return (df)


def calcul(colonne: list):
    count = len(colonne)
    return count


def affichage(df: pd.DataFrame) -> None:
    for name, value in df.items():
        print(name)
        count = calcul(value)
        print("count       ", count)


def main(args: list[str]) -> None:
    if len(args) != 2:
        error("nombre d'arguments incorrect")
    file = args[1]
    df = load_file(file)
    new_df = clean_data_frame(df)
    affichage(new_df)
            

if __name__ == "__main__":
    main(sys.argv)
