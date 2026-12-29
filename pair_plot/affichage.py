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


def remove_missing_values(feature: pd.Series) -> list:
    """Retourne une liste sans les valeurs NaN."""
    clean = []
    for val in feature:
        if pd.notna(val):
            clean.append(val)
    return clean


def affichage(df: pd.DataFrame, df_rav: pd.DataFrame, df_gry: pd.DataFrame,
              df_sly: pd.DataFrame, df_huf: pd.DataFrame,
              features: list) -> None:
    """Affiche la matrice de nuages de points (pair plot) colorée par maison.
    La diagonale affiche un histogramme par feature.
    """
    maisons = [
        (df_gry, "red", "Gryffindor"),
        (df_rav, "blue", "Ravenclaw"),
        (df_sly, "green", "Slytherin"),
        (df_huf, "gold", "Hufflepuff")
    ]
    n = len(features)
    fig, axes = plt.subplots(n, n, figsize=(n * 2, n * 2))
    fig.suptitle("Pair Plot — Hogwarts", fontsize=14)

    for i, feat_y in enumerate(features):
        for j, feat_x in enumerate(features):
            ax = axes[i][j]
            ax.tick_params(labelsize=5)

            if i == j:
                min_val = df[feat_x].min()
                max_val = df[feat_x].max()
                for df_maison, couleur, _ in maisons:
                    vals = remove_missing_values(df_maison[feat_x])
                    ax.hist(vals, range=(min_val, max_val),
                            alpha=0.5, color=couleur, bins=20)
            else:
                for df_maison, couleur, _ in maisons:
                    vals_x, vals_y = remove_missing_pairs(
                        df_maison[feat_x], df_maison[feat_y]
                    )
                    ax.scatter(vals_x, vals_y, alpha=0.3, s=1, color=couleur)

            if i == n - 1:
                ax.set_xlabel(feat_x, fontsize=6, rotation=15, ha="right")
            else:
                ax.set_xticklabels([])
            if j == 0:
                ax.set_ylabel(feat_y, fontsize=6, rotation=15, ha="right")
            else:
                ax.set_yticklabels([])

    handles = [
        plt.Line2D([0], [0], marker="o", color="w",
                   markerfacecolor=c, label=nom, markersize=6)
        for _, c, nom in maisons
    ]
    fig.legend(handles=handles, loc="upper right", fontsize=8)
    plt.tight_layout()
    plt.show()
