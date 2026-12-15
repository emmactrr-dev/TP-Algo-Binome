
from random import choice
def page9907(game_state: dict) -> int:
    res : int = -2

    print("Tu réussis à ouvrir le coffre:")

    print("De l'eau d'amande!")
    game_state["inventaire"].append("eau d'amande")
    print("Une pelle!")
    game_state["inventaire"].append("pelle")

    print("La wig du J.!")
    game_state["inventaire"].append("wig du J")



    return res

