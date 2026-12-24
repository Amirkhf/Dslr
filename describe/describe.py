import pandas as pd
import utils
import calcul


def describe(df: pd.DataFrame):
    utils.write_features(df)
    calcul.calcul(df)