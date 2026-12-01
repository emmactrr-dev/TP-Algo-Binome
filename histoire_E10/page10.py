## Porte de la Chance

from OUTILS.combat import partie_bataille
def page10(game_state: dict) -> int:
    res : int = -2

    print("")

    print("Tu trouves un jeu de cartes, avec un fantôme. (qui ne peut toucher que les cartes)")

    jeu_gagne : bool = partie_bataille(game_state)

    if jeu_gagne:
        res = 12
    else:
        print("tu te fais posséder et tu repars dans le ravin de serpents")
        res = -1

    return res