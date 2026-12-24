import pandas as pd


def calcul(df: pd.DataFrame):
    count(df)
    mean(df)
    std(df)


def count(df: pd.DataFrame) -> None:
    """on affiche le nombre d'éléments remplie dans une
        collone pour voir par la suite si il nous en manque"""
    list_count = []
    result = "count    "
    for name, feature in df.items():
        count = 0
        for value in feature:
            if pd.notna(value):
                count += 1
        list_count.append(str(count))
    result += "          ".join(list_count)
    print(result + "\n")


def mean(df: pd.DataFrame) -> None:
    list_mean = []
    result = "mean     "
    for name, feature in df.items():
        mean = moyenne(feature)
        list_mean.append(str(mean))
    result += "         ".join(list_mean)
    print(result)


def moyenne(features: list):
    moyenne = 0
    i = 0
    for value in features:
        if pd.notna(value):
            moyenne += value
            i += 1
    return moyenne / i


def ecart(list_ecart: list) -> float:
    new_list = []
    for value in list_ecart:
        new_list.append(value * value)


def std(df: pd.DataFrame) -> int:
    list_ecart = []
    for name, features in df.items():
        mean = moyenne(features)
        for value in features:
            list_ecart.append(value - mean)








