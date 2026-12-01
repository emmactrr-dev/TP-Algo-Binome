def page23015(game_state: dict) -> int:
    res : int = -2

    game_state["a cherché piece 2301"] = True

    # on sait que force = 3: il reste soit INTELLIGENCE soit CHANCE pour être à 2
    if game_state["competences"]["INTELLIGENCE"] == 2:
        print("Tu trouves une lampe torche")
        game_state["inventaire"].append("lampe torche")
    else:
        print("Tu trouves un poulet en caoutchouc.")
        game_state["inventaire"].append("poulet")
    
    res = 2301
