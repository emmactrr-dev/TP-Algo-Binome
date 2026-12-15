from OUTILS.divers import afficher_page_backrooms
def page9902(game_state: dict) -> int:
    res : int = -2

    print("")
    print("///") 
    # DEVANT LE JOUEUR SE TROUVE UN COULOIR, AU MILIEU DUQUEL SE TROUVE UN LARGE TROU QUI FAIT LA LARGEUR ENTIERE DU COULOIR, LE TROU A L'AIR SANS FIN
    # IL EST BEAUCOUP PLUS LONG QUE LE RAVIN DE SERPENT
    # AU DESSUS DU TROU, UNE LAMPE QUI PEND DU PLAFOND, QUI ILLUMINE SON DÉBUT SANS MONTRER SA FIN
    # LE JOUEUR DOIT PASSER DE L'AUTRE COTE
    # FORCE: TU FAIS TARZAN AVEC LA LAMPE
    # FORCE 2 : TU ESSAYES DE SAUTER ENCORE (impossible)
    # CHANCE: XXX (Tu te laisses tomber?)
    # INTELLIGENCE: RIEN [TU REPARS EN ARRIERE ET TU VAS CHERCHER LA PLANCHE QUI TE LAISSE PASSER] 
    # (PEUT ETRE DIRE AU JOUEUR "tu sens qu'il serait prudent d'aller chercher un outil) si intelligence haute")

    pages_adjacentes : dict = {"1": 9910, "2": 9911, "3": 9912, "4": 9901}

    afficher_page_backrooms(pages_adjacentes)

    print("1: Tu tentes une tarzan avec la lampe")
    if game_state["a sauté pdt piece 2"]:
        print("2: Tu essayes de sauter, ça a marché la dernière fois.")
    else:
        print("2: Tu essayes de sauter.")
    print("3: [CHANCE]")
    print("4: Tu repars en arrière.")


    choix: str = input("> ").upper()

    if choix in pages_adjacentes:
        res = pages_adjacentes[choix]
    else:
        print("Choix invalide")
        res = 9902

    return res
