import math
import pandas as pd


def sum(iter: list) -> int:
    """Retourne la somme des éléments de la liste."""
    value = 0
    for element in iter:
        value += element
    return (value)


def len_list(feature: list) -> int:
    """Retourne le nombre de valeurs non manquantes, moins 1.
    Sert de diviseur (n - 1) pour l'écart-type.
    """
    i = 0
    for value in feature:
        if pd.notna(value):
            i += 1
    return i - 1


def moyenne(features: list):
    """Retourne la moyenne des valeurs de la liste."""
    moyenne = 0
    i = 0
    for value in features:
        moyenne += value
        i += 1
    return moyenne / i


def ecart_type(list_ecart: list) -> float:
    """Retourne l'écart-type à partir des écarts à la moyenne."""
    new_list = []
    for value in list_ecart:
        new_list.append(value * value)
    sum_ecart = sum(new_list)
    len = len_list(list_ecart)
    return math.sqrt(sum_ecart / len)
