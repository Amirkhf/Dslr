import pandas as pd
import matplotlib.pyplot as plt


def affichage(df: pd.DataFrame, df_rav: pd.DataFrame, df_gry: pd.DataFrame,
              df_sly: pd.DataFrame, df_huf: pd.DataFrame) -> None:
    """Affiche un histogramme par matière, avec une couleur par maison.
    Les notes manquantes sont ignorées.
    """
    maisons = [
        (df_gry, "red", "Gryffindor"),
        (df_rav, "blue", "Ravenclaw"),
        (df_sly, "green", "Slytherin"),
        (df_huf, "yellow", "Hufflepuff")
    ]
    for name in df_gry.columns:
        if name != "Hogwarts House":
            plt.figure()
            plt.title(name)
            min_val = df[name].min()
            max_val = df[name].max()
            for df_maison, couleur, nom_maison in maisons:
                list_value = []
                for value in df_maison[name]:
                    if pd.notna(value):
                        list_value.append(value)
                plt.hist(list_value, range=(min_val, max_val), alpha=0.5,
                         color=couleur, label=nom_maison)
            plt.legend()
    plt.show()
