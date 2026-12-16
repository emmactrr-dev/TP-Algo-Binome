def page9906(game_state: dict) -> int:
    res : int = -2


    print("Que faire maintenant?")
    print("1- Aller en avant . 2- Repartir en arrière")

    choix : str = input("> ")

    if choix == "1":
        res = 9920
    elif choix == "2":
        res = 9901
    else:
        print("Choix invalide!")
        res = 9906
    
    return res
