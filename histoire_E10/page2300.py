def page2300(game_state : dict) -> int: # début chasse
    res : int = -2

    print("")

    print("Tu as devant toi un couloir et 2 portes sur les côtés")
    print("Tu entends encore ces mêmes bruits, comme une voix distante, qui vient de la porte de droite")
    print(". . .")

    print("TENSION:", game_state["tension"])

    choix : str = input("COULOIR / GAUCHE / DROITE").upper()

    if choix == "COULOIR":
        game_state["tension"] -= 1
        res = 2303
    elif choix == "GAUCHE":
        game_state["tension"] -= 1 
        res = 2301
    elif choix == "DROITE":
        game_state["tension"] -= 4
        res = 2302
    else:
        print("Choix invalide!")
        game_state["tension"] -= 1
        res = 2300
    return res



#Couloir : -1
#Piece : +2
#Chercher la piece +1 . +2 . +3
