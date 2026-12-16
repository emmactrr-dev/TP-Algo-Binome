def page22(game_state: dict) -> int:
    res : int = -2

    print("")
    
    print("""Tu décides donc de rester sur ton choix principal :
trouver une sortie. Il n’y a aucune autre porte ou issue autre que celle dont tu viens,
tu retournes alors à la salle qui contient le ravin. Grâce à ton armure, tu traverses le
ravin sans problème, tu peux alors continuer ton aventure.""")


    print("Devant toi, il y a un couloir, et à ta droite, il y a un trou dans le sol, dans lequel tu pourrais sauter sans danger, tu vois à travers la porte d'un ascenseur")
    print("1- Couloir . 2- Trou")

    choix : str = input("> ")
    if choix == "1":
        res = 2300
    elif choix == "":
        res = 12
    else:
        print("Choix Invalide!")
        res = 22

    return res