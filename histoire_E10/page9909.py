
from random import choice
def page9909(game_state: dict) -> int:
    res : int = -2

    print("Tu réussis à ouvrir le coffre:")

    print("De l'eau d'amande!")
    game_state["inventaire"].append("eau d'amande")
    print("Une pelle!")
    game_state["inventaire"].append("pelle")

    p : int = choice([1,2])
    if p == 1:
        print("La wig du J.!")
        game_state["inventaire"].append("wig du J")
    else:
        print("///")



    return res

