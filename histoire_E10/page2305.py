from ASCII.ascii_bowling import ascii_bowling
def page2305(game_state: dict) -> int:
    res : int = -2

    print("")

    print("""Tu choisis d’avancer dans le couloir à ta gauche. Il est beaucoup plus court que celui que tu as traversé précédemment, et il te conduit dans une nouvelle pièce, qui à l’air d’être une salle de bowling. L’atmosphère est pesante, malgré que la pièce soit colorée. Il n’y a personne, aucune paire de chaussure, aucune quilles, le lieu abandonné a une ambiance particulière. Que souhaites-tu faire ? """)

    ascii_bowling()

    print("1- Aller au comptoir . 2- Aller vers les pistes . 3- Repartir en arrière")

    choix : str = input("> ")

    if choix == "1":
        res = 2310
    elif choix == "2":
        res = 2311
    elif choix == "3":
        res = 2303
    else:
        print("Choix invalide")
        res = 2305


    return res