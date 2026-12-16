from OUTILS.divers import prendre_degats
def page20(game_state: dict) -> int:
    res : int = -2
    
    print("""Tu décides de te battre, même si ta force n’est
pas ta plus grande réussite… Malgré tout, tu réussis à te sortir de ce ravin, et les
serpents ne sont désormais plus une menace pour toi. Malheureusement pour toi, ce
n’était pas le meilleur choix à faire, tu prends donc trois dégâts.""")

    prendre_degats(game_state, 3)
    res = 4

    return res