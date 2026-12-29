import pandas as pd
import utils
import affichage


def describe(df: pd.DataFrame):
    """Affiche l'en-tête puis les statistiques de chaque colonne."""
    affichage.write_features(df)
    new_features = utils.clean_features(df)
    calcul(new_features)


def calcul(df: list[list][float]):
    """Affiche toutes les statistiques, ligne par ligne."""
    affichage.count(df)
    affichage.mean(df)
    affichage.std(df)
    affichage.min(df)
    affichage.quartile(df, "25%", 0.25)
    affichage.quartile(df, "50%", 0.50)
    affichage.quartile(df, "75%", 0.75)
    affichage.max(df)
