def page2310(game_state: dict) -> int:
    res : int = -2

    print("")

    print("""Tu t’avances vers le comptoir, et tu passes de l’autre côté de celui-ci. 
    Tu essayes de regarder dans les étagères et les tiroirs une aide potentielle, mais rien. 
    Ensuite tu te tournes vers la caisse, tu tentes de la forcer : elle est ouverte.
    Il n’y a rien d’autre qu’un petit bout de papier plié en quatre, que tu t’empresses d’ouvrir. 
    Le papier ressemble à une carte, et il y a deux points d’indiqués : le premier est vert et est accompagné d’une petite flèche avec marquée “YOU”. 
    Le deuxième point est rouge mais il n’a aucune indication.""")

    carte : list = [["X", "\033[92mX\033[00m", "X", "X"],[" ", "X", "X", "\033[91mX\033[00m"]]

    game_state["carte"] = True

    print("")
    print("CARTE:")
    afficher_carte(carte)

    print("Repartir en arrière? Y/N")
    choix : str = input("> ").upper()

    if choix == "Y":
        res = 2305
    elif choix == "N":
        res = 2310
    else:
        print("Choix invalide!")
        res = 2310

    return res

def afficher_carte(carte: list) -> None:
    res: None = None

    for u in carte:
        for v in u:
            print(v + " ", end="")
        print("\n")

    return res