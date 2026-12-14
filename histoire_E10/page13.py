def page13(game_state: dict) -> int:
    res : int = -2
    force : int = game_state["competences"]["FORCE"]

    if force == 3 or (force == 2 and "dague" in game_state["inventaire"]):
        res = 19

    elif force == 2 or (force == 1 and "dague" in game_state["inventaire"]):
        res = 20
        
    elif force == 1:
        res = 21

    return res