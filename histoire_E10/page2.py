from ASCII.ascii_serpent import ascii_serpent
from OUTILS.divers import prendre_degats
def page2(game_state: dict) -> int:
    res : int = -2

    print("")


    print("""Tu as réussi à sortir de ta cellule, c’est une première victoire, mais ce n’est que le
début. Tu n’as même pas eu le temps de regarder autour de toi que tu remarques
que devant toi se trouve un ravin rempli de serpents. Tu n’as pas d'autre choix que
de passer par là pour espérer te sortir de cet endroit. Que décides-tu de faire ?""")

    ascii_serpent()

    print("1- Tu te bats comme un.e vaillant.e guerrier/ère . 2- Tu sautes au dessus du ravin . 3- Tu cherches la pièce pour t'aider")
    
    choix : str = input("> ")


    if choix == "1":
        res = 13
        
    elif choix == "2":
        game_state["a saute pdt piece 2"] = True
        res = 14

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

