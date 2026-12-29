import pandas as pd


def clean_file(df: pd.DataFrame) -> None:
    """Retire les colonnes inutiles : index, noms, date de naissance et main."""
    df = df.drop(columns=["Index", "First Name",
                          "Last Name", "Birthday",
                          "Best Hand"], errors="ignore")
    return df


def group_by_house(df: pd.DataFrame):
    """Sépare les élèves en quatre DataFrames, un par maison."""
    df_ravenclaw = df[df["Hogwarts House"] == "Ravenclaw"].copy()
    df_gryffindor = df[df["Hogwarts House"] == "Gryffindor"].copy()
    df_slytherin = df[df["Hogwarts House"] == "Slytherin"].copy()
    df_hufflepuff = df[df["Hogwarts House"] == "Hufflepuff"].copy()
    return df_ravenclaw, df_gryffindor, df_slytherin, df_hufflepuff
