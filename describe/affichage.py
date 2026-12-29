import pandas as pd
import calcul


def write_features(df: pd.DataFrame) -> None:
    """Affiche l'en-tête du tableau avec le nom des colonnes."""
    colonnes = "   ".join(df.columns)
    true_colonnes = colonnes.replace("Index   ", "        ")
    print(true_colonnes)


def count(df: list[list][float]) -> None:
    """Affiche le nombre de valeurs remplies de chaque colonne.
    Permet de repérer les colonnes où il manque des données.
    """
    list_count = []
    result = "count    "
    for name in df:
        count = 0
        for value in name:
            count += 1
        list_count.append(str(count))
    result += "          ".join(list_count)
    print(result + "\n")


def mean(df: list[list][float]) -> None:
    """Affiche la moyenne de chaque colonne."""
    list_mean = []
    result = "mean     "
    for name in df:
        mean = calcul.moyenne(name)
        list_mean.append(str(mean))
    result += "         ".join(list_mean)
    print(result)


def std(df: list[list][float]) -> int:
    """Affiche l'écart-type de chaque colonne."""
    result = []
    affichage = "std   "
    for name in df:
        list_ecart = []
        mean = calcul.moyenne(name)
        for value in name:
            list_ecart.append(value - mean)
        result.append(str(calcul.ecart_type(list_ecart)))
    affichage += "          ".join(result)
    print(affichage)


def min(df: list[list][float]):
    """Affiche la plus petite valeur de chaque colonne."""
    list_min = []
    result = "min     "
    for name in df:
        new_features = sorted(name)
        min = new_features[0]
        list_min.append(str(min))
    result += "         ".join(list_min)
    print(result)


def quartile(df: list[list[float]], nom: str, pourcentage: float) -> None:
    result = nom + "     "
    for name in df:
        tri = sorted(name)
        position = pourcentage * (len(tri) - 1)
        i = int(position)
        valeur = tri[i] + (position - i) * (tri[i + 1] - tri[i])
        result += str(valeur) + "         "
    print(result)


def max(df: list[list][float]):
    """Affiche la plus grande valeur de chaque colonne."""
    list_max = []
    result = "max     "
    for name in df:
        new_features = sorted(name)
        max = new_features[len(new_features) - 1]
        list_max.append(str(max))
    result += "         ".join(list_max)
    print(result)
