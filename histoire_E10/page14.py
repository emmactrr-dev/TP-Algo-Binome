def page14(game_state: dict) -> int:
    res : int = -2

    chance : int = game_state["competences"]["CHANCE"]
    force : int = game_state["competences"]["FORCE"]
    if force == 3:
        res = 15

    elif chance == 3:
        res = 16

    elif chance == 2:
        res = 17

    elif chance == 1:
        res = 18

    return res