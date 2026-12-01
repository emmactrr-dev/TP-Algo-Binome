def page23021(game_state: dict) -> int: # piece 2302 allumée
    res : int = -2

    print("TENSION:", game_state["tension"])

    # le bruit fait réagir le monstre mais pas la lumière (a decrire)

    print("1. Avance . 2. Retourne sur tes pas")
    choix : str = input("> ")

    if choix == "1":
        print("tu deviens son gouter")
        res = -2

    else:
        print("tu cavales")
        res = 2300
    

    return res