import pandas as pd
import math


def calcul(df: pd.DataFrame):
    count(df)
    mean(df)
    std(df)
    min(df)
    max(df)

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


def sum(iter: list) -> int:
    value = 0
    for element in iter:
        value += element
    return (value)


def len_list(feature: list) -> int:
    i = 0
    for value in feature:
        if pd.notna(value):
            i += 1
    return i - 1


def ecart_type(list_ecart: list) -> float:
    new_list = []
    for value in list_ecart:
        new_list.append(value * value)
    sum_ecart = sum(new_list)
    len = len_list(list_ecart)
    return math.sqrt(sum_ecart / len)


def std(df: pd.DataFrame) -> int:
    result = []
    affichage = "std   "
    for name, features in df.items():
        list_ecart = []
        mean = moyenne(features)
        for value in features:
            if pd.notna(value):
                list_ecart.append(value - mean)
        result.append(str(ecart_type(list_ecart)))
    affichage += "          ".join(result)
    print(affichage)


def sort_list(feature: list) -> list:
    list_sorted = []
    n = len(feature)
    i = 0
    while (i < n):
        min_val = feature[i]
        j = i + 1
        while (j < n):
            if (feature[j] < min_val):
                min_val = feature[j]
            j += 1
        list_sorted.append(min_val)
        i += 1
    return list_sorted


def min(df: pd.DataFrame):
    list_min = []
    result = "min     "
    for name, features in df.items():
        new_features = sorted(features)
        min = new_features[0]
        list_min.append(str(min))
    result += "         ".join(list_min)
    print(result)

    
def max(df: pd.DataFrame):
    list_max = []
    result = "max     "
    for name, features in df.items():
        new_features = sorted(features)
        max = new_features[len(new_features) - 1]
        list_max.append(str(max))
    result += "         ".join(list_max)
    print(result)
