from OUTILS.divers import ajouter_tension
def page2301(game_state: dict) -> int:
    res : int = -2

    print("")

    print("""Le seul objet que tu arrives à discerner est la baignoire au milieu de la salle de bain.
Il y a aussi une autre porte, de l’autre côté de la pièce. Encore une fois, tu te
demandes si cette pièce mène à la sortie ou non, peut-être que cette porte n’était
pas le bon choix à faire. Tu remarques qu’il y a des étagères sur les deux côtés de la
pièce. Que préfères-tu faire ?""")
    
    choix : str = input("1. Continuer . 2. Chercher . 3. Repartir en arrière")
    if choix == "1":
        res = 2304
    elif choix == "2" and not game_state["a cherché piece 2301"]:
        ajouter_tension(game_state, 3)
        res = 23015
    elif choix == "3":
        print("""Tu sens que tu n’es pas à l’aise ici, ton stress augmente
considérablement, tu n’es pas sûre que ce soit la bonne direction, tu choisis plutôt
de retourner dans le couloir et prendre une autre direction.""")
        res = 2300
    else:
        print("Choix invalide!")
        res = -2
    return res