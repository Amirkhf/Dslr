import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import utils
import describe


def main(args: list[str]) -> None:
    """Vérifie les arguments, charge le fichier et lance describe."""
    if len(args) != 2:
        utils.error("nombre d'arguments incorrect")
    file = args[1]
    df = utils.load_file(file)
    df = utils.clean_data_frame(df)
    describe.describe(df)


if __name__ == "__main__":
    main(sys.argv)
