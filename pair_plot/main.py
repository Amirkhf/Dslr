import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import utils
from donnees import clean_file, group_by_house, get_numeric_features
from affichage import affichage


def main(args: list[str]) -> None:
    """Vérifie les arguments, charge le fichier et affiche le pair plot."""
    if len(args) != 2:
        utils.error("nombre d'arguments incorrect")
    file = args[1]
    df = utils.load_file(file)
    df = clean_file(df)
    features = get_numeric_features(df)
    df_rav, df_gry, df_sly, df_huf = group_by_house(df)
    affichage(df, df_rav, df_gry, df_sly, df_huf, features)


if __name__ == "__main__":
    main(sys.argv)
