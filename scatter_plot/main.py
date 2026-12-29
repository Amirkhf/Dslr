import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import utils
import pandas as pd
import matplotlib.pyplot as plt


def remove_missing_pairs(feature_x: pd.Series, feature_y: pd.Series) -> tuple:
    """Retourne deux listes sans les paires où l'une des deux valeurs est NaN."""
    clean_x = []
    clean_y = []
    for val_x, val_y in zip(feature_x, feature_y):
        if pd.notna(val_x) and pd.notna(val_y):
            clean_x.append(val_x)
            clean_y.append(val_y)
    return clean_x, clean_y


def plot_scatter(values_x, label_x, values_y, label_y):
    """Affiche un scatter plot entre deux features."""
    plt.scatter(values_x, values_y, alpha=0.5, s=10)
    plt.title(f"{label_x} vs {label_y}")
    plt.xlabel(label_x)
    plt.ylabel(label_y)
    plt.show()


def plot_all_feature_pairs(df: pd.DataFrame):
    """Affiche un scatter plot pour chaque paire de features distinctes du DataFrame."""
    for label_x, feature_x in df.items():
        for label_y, feature_y in df.items():
            if label_x != label_y:
                values_x, values_y = remove_missing_pairs(feature_x, feature_y)
                plot_scatter(values_x, label_x, values_y, label_y)


def main(args: list[str]) -> None:
    """Vérifie les arguments, charge le fichier et lance le scatter plot."""
    if len(args) != 2:
        utils.error("nombre d'arguments incorrect")
    file_path = args[1]
    df = utils.load_file(file_path)
    df = utils.clean_data_frame(df)
    plot_all_feature_pairs(df)


if __name__ == "__main__":
    main(sys.argv)
