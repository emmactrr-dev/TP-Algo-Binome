from OUTILS.divers import ajouter_tension
def page2300(game_state : dict) -> int: # début chasse
    res : int = -2

    print("")

    print("Tu as devant toi un couloir et 2 portes sur les côtés")
    print("Tu entends encore ces mêmes bruits, comme une voix distante, qui vient de la porte de droite")
    print(". . .")



    choix : str = input("COULOIR / GAUCHE / DROITE").upper()

    if choix == "COULOIR":
        ajouter_tension(game_state, -1)
        res = 2303
    elif choix == "GAUCHE":
        ajouter_tension(game_state, -1) 
        res = 2301
    elif choix == "DROITE":
        ajouter_tension(game_state, -4)
        res = 2302
    else:
        print("Choix invalide!")
        ajouter_tension(game_state, -1)
        res = 2300
    return res



#Couloir : -1
#Piece : +2
#Chercher la piece +1 . +2 . +3
