import pandas as pd


def clean_file(df: pd.DataFrame) -> pd.DataFrame:
    """Retire les colonnes non numériques sauf Hogwarts House."""
    cols_to_drop = ["Index", "First Name", "Last Name", "Birthday", "Best Hand"]
    df = df.drop(columns=cols_to_drop, errors="ignore")
    return df


def group_by_house(df: pd.DataFrame):
    """Sépare les élèves en quatre DataFrames, un par maison."""
    df_ravenclaw = df[df["Hogwarts House"] == "Ravenclaw"].copy()
    df_gryffindor = df[df["Hogwarts House"] == "Gryffindor"].copy()
    df_slytherin = df[df["Hogwarts House"] == "Slytherin"].copy()
    df_hufflepuff = df[df["Hogwarts House"] == "Hufflepuff"].copy()
    return df_ravenclaw, df_gryffindor, df_slytherin, df_hufflepuff


def get_numeric_features(df: pd.DataFrame) -> list:
    """Retourne la liste des noms de colonnes numériques (hors Hogwarts House)."""
    features = []
    for col in df.columns:
        if col != "Hogwarts House" and pd.api.types.is_numeric_dtype(df[col]):
            features.append(col)
    return features
