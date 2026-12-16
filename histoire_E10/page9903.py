from OUTILS.combat import combat
from ASCII.ascii_colorman import ascii_colorman
def page9903(game_state: dict) -> int:
    res : int = -2

    print("")

    ascii_colorman()

    combat_gagne: bool = combat(game_state, {"nom":"Color Man", "pv":25, "defense":1, "attaque":4, "mult attaque puissante" : 3, "chance attaque puissante": .2})

    if combat_gagne:
        print("Tu as réussi à vaincre le monstre, son cadavre gît sur le sol.")
        res = 9904
    else:
        res = -1

    return res
