from OUTILS.divers import prendre_degats
def page18(game_state: dict) -> int:
    res : int = -2

    print("""La chance est la compétence qui te caractérise le moins, et malgré
tout tu espères réussir à sauter suffisamment haut pour te sortir de cette pièce.
Spoiler alert : tu as flop, tu as trébuché et tu es directement tombé dans le ravin.
Cependant, tu ne meurs pas, tu te sens aspiré par un tunnel, et tu chutes sur un sol
sec et rocailleux. Tu prends deux dégâts à cause de cela, mais tu survis c’est le plus
important, tu peux donc continuer ton aventure, en faisant attention à tes choix.""")
    prendre_degats(game_state, 2)
    res = 5

    return res