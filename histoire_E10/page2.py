

from OUTILS.divers import prendre_degats
def page2(game_state: dict) -> int:
    res : int = -2

    print("")


    print("""Tu as réussi à sortir de ta cellule, c’est une première victoire, mais ce n’est que le
début. Tu n’as même pas eu le temps de regarder autour de toi que tu remarques
que devant toi se trouve un ravin rempli de serpents. Tu n’as pas d'autre choix que
de passer par là pour espérer te sortir de cet endroit. Que décides-tu de faire ?""")
    print("1- Tu te bats comme un.e vaillant.e guerrier/ère . 2- Tu sautes au dessus du ravin . 3- Tu cherches la pièce pour t'aider")
    
    choix : str = input("> ")

    force : int = game_state["competences"]["FORCE"]

    if choix == "1":
        res = 13
        
    elif choix == "2":
        chance :int = game_state["competences"]["CHANCE"]
        if force == 3:
            print("""Tu fais le choix d’essayer de sauter au-dessus du ravin, ce qui est une
très bonne idée car, grâce à ta force, tu réussis à sauter TELLEMENT haut, à un
point ou tu as quitté la pièce avec le ravin, pour te retrouver dans la salle juste au-
dessus. Ce choix t’as donc permis de passer l’épreuve des serpents, bien joué""")
            res = 3
        elif chance == 3:
            print("""Tu as conscience de ta chance, et tu espères te sortir de cette
situation en faisant le choix le plus risqué : sauter. Ce choix te réussit puisque tu
arrives à sauter au-dessus du ravin, sans que les serpents ne te mordent. Tu peux
alors passer à la suite de ton aventure.""")
            res = 4
        elif chance == 2:
            print("""Tu as conscience de ta chance, et tu espères te sortir de cette
situation en faisant le choix le plus risqué : sauter. Tu réussis à passer au-dessus du
ravin grâce à ton saut, mais malheureusement pour toi, tu n’as pas sauté
suffisamment haut, et des serpents parmi ceux du ravin ont réussi à te mordre, ce
qui t’affaiblit encore plus. Tu prends donc 3 dégâts, fais attention à toi…""")
            prendre_degats(game_state, 3)
            res = 4
        elif chance == 1:
            print("""La chance est la compétence qui te caractérise le moins, et malgré
tout tu espères réussir à sauter suffisamment haut pour te sortir de cette pièce.
Spoiler alert : tu as flop, tu as trébuché et tu es directement tombé dans le ravin.
Cependant, tu ne meurs pas, tu te sens aspiré par un tunnel, et tu chutes sur un sol
sec et rocailleux. Tu prends deux dégâts à cause de cela, mais tu survis c’est le plus
important, tu peux donc continuer ton aventure, en faisant attention à tes choix.""")
            res = 5

    elif choix == "3":
        
        if game_state["piece 2 cherchée"]:
            print("Tu as déjà cherché cette pièce, tu ne trouves rien d'autre")
            res = 2
            
        else:
            res = 7
            

    else:
        print("Choix invalide!")
        return 2

    return res

