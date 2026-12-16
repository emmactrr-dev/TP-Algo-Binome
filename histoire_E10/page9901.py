from OUTILS.divers import afficher_page_backrooms
def page9901(game_state: dict) -> int:
    res : int = -2

    print("")

    print("""Tu observes la pièce dans laquelle tu te trouves : il y a deux issues. Ce sont
deux couloirs qui se situent aux deux extrémités de la pièce Il n’y a aucune
indication, tu dois donc suivre ton instinct. Ou pars-tu?""")

    pages_adjacentes : dict = {"N": 9902, "S": 9903}

    afficher_page_backrooms(pages_adjacentes)

    choix: str = input("> ").upper()

    if choix in pages_adjacentes:
        res = pages_adjacentes[choix]
    else:
        print("Choix invalide")
        res = 9901

    return res