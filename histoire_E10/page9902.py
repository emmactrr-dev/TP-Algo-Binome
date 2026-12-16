from OUTILS.divers import afficher_page_backrooms
from ASCII.ascii_gros_trou import ascii_gros_trou
def page9902(game_state: dict) -> int:
    res : int = -2

    print("")
    
    ascii_gros_trou()

    print("""Tu décides d'aller dans le premier couloir. Celui-ci s’assombrit au fur et à mesure
que tu avances. Il semble qu’il n’y ait rien ni personne, aucun indice, aucune aide. Tu
continues d’avancer, mais le tunnel est si long que tu perds espoir d’une potentielle
issue. Tu marches pendant une éternité dans le noir complet. Petit à petit, une
lumière a fini par percer, éclairant enfin le couloir. Mais juste au moment où tu y vois
clair, le sol s'arrête net devant un gouffre immense, totalement impossible à
traverser. Au-dessus de ce gouffre se trouve un immense lustre en cristal, dont la
taille est telle qu’il rafle le sol en se balançant sur le vide.""")

    print("1: Tu tentes une tarzan avec la lampe")
    if game_state["a saute pdt piece 2"]:
        print("2: Tu essayes de sauter, ça a marché la dernière fois.")
    else:
        print("2: Tu essayes de sauter.")
    print("3: Tu te laisses tomber")
    print("4: Tu repars en arrière.")

    if "planche" in game_state["inventaire"]:
        print("PLANCHE: Tu essayes d'utiliser la planche pour traverser le chemin.")

    choix: str = input("> ").upper()

    if choix == "1":
        res = 9910
    elif choix == "2":
        res = 9913
    elif choix == "3":
        res = 9914
    elif choix == "4":
        res = 9901
    elif choix == "PLANCHE" and "planche" in game_state["inventaire"]:
        res = 9915
    else:
        print("Choix invalide")
        res = 9902

    return res
