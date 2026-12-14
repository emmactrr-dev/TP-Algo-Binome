from OUTILS.divers import prendre_degats

def page17(game_state: dict) -> int:
    res : int = -2

    print("""Tu as conscience de ta chance, et tu espères te sortir de cette
situation en faisant le choix le plus risqué : sauter. Tu réussis à passer au-dessus du
ravin grâce à ton saut, mais malheureusement pour toi, tu n’as pas sauté
suffisamment haut, et des serpents parmi ceux du ravin ont réussi à te mordre, ce
qui t’affaiblit encore plus. Tu prends donc 3 dégâts, fais attention à toi…""")

    prendre_degats(game_state, 3)
    res = 4
    return res