from ASCII.ascii_colimacon import ascii_colimacon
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
        ascii_colimacon()
        print("""Tu poursuis ton chemin, tu traverses la pièce vitrée, et tu passes la porte de sortie.
Tu fais désormais face à des escaliers tournants, et tu n’as pas d’autres choix que
de monter. Tu montes un nombre incalculable de marches, et une fois arrivé(e) en
haut de ces escaliers, tu n’as pas d'autre choix que de t’arrêter un peu au vu de ta
fatigue. Tu te retrouves encore une fois devant une porte, et tu décides de prendre
appui contre celle-ci, avant de poursuivre ta mission. Lorsque tu ouvres la porte, tu
entres dans un couloir plutôt creepy : très sombre, froid, et avec des flaques d’eau
au sol. Tu sens ta tension augmenter en étant ici. """)
        res = 2300
    elif choix == "2":
        res = 12
    else:
        print("Choix Invalide!")
        res = 22

    return res