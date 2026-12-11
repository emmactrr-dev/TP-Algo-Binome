def page13(game_state: dict) -> int:
    if force == 3 or (force == 2 and "dague" in game_state["inventaire"]):
        print("""Tu as conscience de ta force, tu as confiance
en toi, et tu décides donc de te battre comme un(e) vaillant(e) guerrier(e). Cela te
réussit car tu gagnes ton combat face aux serpents et tu peux passer à la suite de
ton périple sans aucune blessure, bravo à toi !""")
        res = 4
    elif force == 2 or (force == 1 and "dague" in game_state["inventaire"]):
        print("""Tu décides de te battre, même si ta force n’est
pas ta plus grande réussite… Malgré tout, tu réussis à te sortir de ce ravin, et les
serpents ne sont désormais plus une menace pour toi. Malheureusement pour toi, ce
n’était pas le meilleur choix à faire, tu prends donc trois dégâts.""")
        prendre_degats(game_state, 3)
        res = 4
    elif force == 1:
        print("""Malgré ta faiblesse, tu décides d’aller au front face aux serpents, et
c'est le PIRE choix que tu aurais pû effectuer, tu n’est pas digne de continuer cette
aventure. Tu es mort(e) à cause des morsures des serpents, tu n’aurais jamais pû
les battre :/""")
        res = -1