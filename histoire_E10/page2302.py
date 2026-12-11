from OUTILS.divers import ajouter_tension
def page2302(game_state: dict) -> int:
    res : int = -2

    print("""Tu ne sais pas trop quoi faire, la pièce est tellement peu éclairée que tu n’arrives pas
à voir ce qui se trouve dans la pièce.""")

    if "lampe torche" in game_state["inventaire"]:
        print("Veux-tu allumer ta lampe torche? Y/N")
        allume_torche : str = input("> ").upper()

        if allume_torche == "Y":
            ajouter_tension(game_state, 3)
            res = 23021
        else:
            res = 23022
    
    return res