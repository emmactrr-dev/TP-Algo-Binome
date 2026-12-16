from OUTILS.combat import combat
from ASCII.ascii_colorman import ascii_colorman
def page9903(game_state: dict) -> int:
    res : int = -2

    print("")

    print("""Tu choisis d’aller au combat pour affronter ce monstre géant. Après tout, la sortie se trouve peut-être par là. L'air devient soudain plus lourd alors que la silhouette apparaît entièrement face à toi. Ses couleurs primaires tranchent brutalement sur le décor pastel, comme une anomalie visuelle impossible à ignorer. Il n'avance pas d'un pas régulier : chaque mouvement semble saccadé, presque calculé pour déstabiliser""")

    ascii_colorman()

    combat_gagne: bool = combat(game_state, {"nom":"Color Man", "pv":25, "defense":0, "attaque":2, "mult attaque puissante" : 3, "chance attaque puissante": .4})

    if combat_gagne:
        print("Tu as réussi à vaincre le monstre, son cadavre gît sur le sol.")
        game_state["a battu colorman"] = True
        if game_state["coffre ouvert"]:
            res = 9906
        else:
            res = 9904
    else:
        res = -1

    return res
