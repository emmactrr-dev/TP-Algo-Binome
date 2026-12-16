from ASCII.ascii_fenetre import ascii_fenetre
def page23181(game_state: dict) -> int:
    res : int = -2

    print("")
    
    ascii_fenetre()

    print("""Grâce à la carte que tu as trouvé, tu as découvert un chemin qui était caché dans la salle sombre. Tu descends les escaliers qui se présentent devant toi, et cela te conduit dans un souterrain peu éclairé et humide, mais qui te conduit tout droit vers une grande fenêtre couverte de fines planches en bois""")

    print("""“Attention, il arrive… Si tu essayes de casser la vitre, et de forcer le passage, il va venir te chercher.” Ce sont les mots inscrits sur le bois d’une des planches. Tu ne sais pas si tu dois réellement croire ces mots venant d’une personne inconnue. 
Que préfères-tu faire ?""")

    print("1- Casser la vitre et enlever les planches . 2- Faire demi-tour")

    choix : str = input("> ")

    if choix == "1":
        if game_state["competences"]["FORCE"] == 3 or game_state["competences"]["CHANCE"] == 3:
            res = 23182
    
        else:
            print("Tu essayes de t'enfuir, mais tu as pris trop de temps, tu entends derrière toi un rugissement, et avant de pouvoir de retourner, tu meurs de ses crocs.")
            res = -1


    return res