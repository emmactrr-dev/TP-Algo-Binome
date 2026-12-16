def page2303(game_state: dict) -> int:
    res : int = -2

    print("")

    print("""Tu t’enfonces donc dans le couloir, il fait sombre, et il n’y a aucune indication sur une
potentielle sortie. Tu continues d’avancer malgré tout. Soudain, le couloir prend fin,
et donne lieu à deux nouveaux couloirs, qui ne mènent possiblement pas au même
chemin. Encore une fois, il n’y a rien pour t’aider à choisir, tu dois te fier à ton
instinct. Ou choisis-tu d’aller ?""")

    print("1- Gauche . 2- Droite . 3- Repartir vers l'entrée du couloir")
    
    choix : str = input("> ")

    if choix == "1":
        res = 2305
    elif choix == "2":
        res = 2306
    elif choix == "3":
        res = 2300
    else:
        print("Choix invalide!")
        res = 2303

    return res