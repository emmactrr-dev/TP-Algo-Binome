def page2302(game_state: dict) -> int:
    res : int = -2

    print("TENSION:", game_state["tension"])

    if "lampe torche" in game_state["inventaire"]:
        print("Allumer ta lampe torche? Y/N")
        allume_torche : str = input("> ").upper()

        if allume_torche == "Y":
            game_state["tension"] = game_state["tension"] + 3
            res = 23021
        else:
            res = 23022
    
    return res