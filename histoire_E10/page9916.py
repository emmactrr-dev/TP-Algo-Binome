from ASCII.ascii_open_space import ascii_open_space
from ASCII.ascii_distributeur import ascii_distributeur
def page9916(game_state: dict) -> int:
    res : int = -2

    ascii_open_space()

    print("""Tu marches encore un peu dans le tunnel éclairé, et celui-ci débouche sur une
immense salle de travail, avec des bureaux, des ordinateurs, des livres. Un véritable
open space se trouve sous tes yeux. Tu essayes de faire marcher les ordinateurs,
mais aucun ne fonctionne, il n’y a même pas de prises dans cette salle. Tu essayes
de feuilleter les livres dans la recherche d’indices, mais encore une fois, rien,
seulement des dessins et gribouillis bizarres. 

Le bureau semble abandonné, et cela
donne une atmosphère plutôt malaisante à cette pièce, mais tu passes outre. Les
seuls éléments qui semblent fonctionner sont les éclairages, et une machine à café,
qui se trouve sur la droite, à côté d’une fontaine à eau et d’une plante. Tu décides
alors de t’avancer vers la machine, et une fois devant, tu peux voir qu’une note est
collée sur celle-ci. 

“Tout est disponible ici : servez-vous !”. Tu n’as rien d’autre à faire,
la salle n’a aucune issue, à part celle dont tu viens, mais tu n’as pas vraiment envie
de faire demi-tour après tout ce que tu as traversé. La machine contient un clavier, et
ne possède aucune indication sur ce qu’elle contient. Tu décides de demander une
pomme : tu tapes le mot, tu appréhendes un peu. Une fois la touche ENTRÉE tapée,
la machine ne recrache instantanément ce que tu as demandé. Tu réessayes avec
un autre item : pareil, tu l’obtiens. 

Il n’y a aucune menace présente dans le bureau
avec toi, et tu as désormais accès à une machine qui te donne tout ce dont tu as
besoin en illimité. Tu es épuisé(e), et tu n’es pas sûr(e) de vouloir retourner sur tes
pas.""")

    ascii_distributeur()

    print("""Tu retournes en arrière? Y/N""")

    choix : str = input("> ").upper()

    if choix == "Y":
        res = 9901
    elif choix == "N":
        res = 9917
    else:
        print("Choix invalide!")
        res = 9916


    return res