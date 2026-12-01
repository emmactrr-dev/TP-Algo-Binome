def page2301(game_state: dict) -> int:
    res : int = -2

    print("")
    
    choix : str = input("1. Continuer . 2. Chercher . 3. Repartir en arrière")
    if choix == "1":
        res = 2304
    elif choix == "2" and not game_state["a cherché piece 2301"]:
        game_state["tension"] = game_state["tension"] + 3
        res = 23015
    elif choix == "3":
        res = 2300
    else:
        print("Choix invalide!")
        res = -2
    return res