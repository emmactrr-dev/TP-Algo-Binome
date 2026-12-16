from ASCII.ascii_mur_brique import ascii_mur_brique
def page2301(game_state: dict) -> int:
    res : int = -2

    print("")

    print("""Le seul objet que tu arrives à discerner est la baignoire au milieu de la salle de bain.
Il y a aussi une autre porte, de l’autre côté de la pièce. Encore une fois, tu te
demandes si cette pièce mène à la sortie ou non, peut-être que cette porte n’était
pas le bon choix à faire. Tu remarques qu’il y a des étagères sur les deux côtés de la
pièce. Que préfères-tu faire ?""")
    
    print("")

    print("1. Continuer . 2. Chercher . 3. Partir dans le couloir")

    choix : str = input("> ")
    if choix == "1":
        print("""Tu décides d’aller ouvrir la porte pour voir sur quoi elle débouche. Tu
t'avances, tu tournes la poignée, la porte n’est pas verrouillée. Cependant lorsque tu
ouvres la porte, tu te retrouves nez à nez avec un mur de briques. Cette issue est
condamnée, tu n’as donc pas d’autres choix que de faire demi-tour.""")
        ascii_mur_brique()
        res = 2300
    elif choix == "2" and not game_state["piece 2301 cherchee"]:
        res = 23015
    elif choix == "3":
        print("""Tu sens que tu n’es pas à l’aise ici, ton stress augmente
considérablement, tu n’es pas sûre que ce soit la bonne direction, tu choisis plutôt
de retourner dans le couloir et prendre une autre direction.""")
        res = 2300
    else:
        print("Choix invalide!")
        res = 2301

    return res