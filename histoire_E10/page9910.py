def page9910(game_state: dict) -> int:
    res : int = -2

    print("""Tu as confiance en ta force, et tu es persuadé(e) que le lustre peut t’être utile. Tu
décides alors d’essayer de sauter au-dessus du trou, avec l’aide du lustre, avec un
peu de chance ça peut fonctionner. Tu prends de l’élan, tu cours, tu sautes, tu
agrippes le fil, et tu te laisses emmener de l’autre côté du trou. Tu sens que le fil est
fragile, et tu as donc peur qu’il te lâche d’un coup""")

    if game_state["competences"]["FORCE"] == 3:
        print("""Tu arrives sain(e) et sauf/ve de l’autre côté du tunnel. Ton plan a
marché, tu peux donc poursuivre ton chemin.""")
        res = 9916
    else:
        print("""Malheureusement pour toi, tu n’étais pas assez fort(e), et tu n’as pas
réussi à agripper au fil assez longtemps, tu t’es fait(e) aspiré(e) par le vide, sans
possibilité de t’en sortir.""")
        res = 9911

    return res