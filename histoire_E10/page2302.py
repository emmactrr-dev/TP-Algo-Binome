def page2302(game_state: dict) -> int:
    res : int = -2

    print("")

    print("""Tu ne sais pas trop quoi faire, la pièce est tellement peu éclairée que tu n’arrives pas
à voir ce qui se trouve dans la pièce.""")

    
    res = 23022 # Cas de base (pas de lampe torche, ou pas allumée)

    if game_state["carte"]:
        res = 23181
    elif "lampe torche" in game_state["inventaire"]:
        print("Veux-tu allumer ta lampe torche? Y/N")
        allume_torche : str = input("> ").upper()

        if allume_torche == "Y":
            res = 23021


    

    return res