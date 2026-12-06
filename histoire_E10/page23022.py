from OUTILS.divers import ajouter_tension
def page23022(game_state: dict) -> int:
    res : int = -2

    # piece sombre
    print("1. Parler . 2. Repartir en arriere. 3. Avancer")
    choix : str = input("> ")

    if choix == "1":
        ajouter_tension(game_state, 1)
        #reaction au bruit
        
        if "poulet" in game_state["inventaire"]:
            lance_le_poulet : str = input("Lance le poulet? Y/N").upper()
            
            if lance_le_poulet == "Y":
                res = 23023

            else:
                res = 23022
            
    elif choix == "2":
        res = 2300

    elif choix == "3":
        res = -2


    return res