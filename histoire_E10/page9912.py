def page9912(game_state: dict) -> int:
    res : int = -2

    print("")

    choix_possibles : list = ["Essayer de défoncer la porte", "Essayer de crocheter la porte", "Essayer d'ouvrir la porte"]

    texte_a_afficher : str = ""

    choix_deja_effectues : list = game_state["choix_fin_cellule"]
    for i in range(1,4):
        if i in choix_deja_effectues:
            texte_a_afficher += "/"*(len(choix_possibles[i-1]) + 3)
        else:
            texte_a_afficher += str(i) + "- " + choix_possibles[i-1]
        if i != 3:
            texte_a_afficher += " . "

    abandon : bool = False
    if 1 in choix_deja_effectues and 2 in choix_deja_effectues and 3 in choix_deja_effectues:
        abandon = True
        print("Abandonne.")
    else:
        print(texte_a_afficher)

    choix : str = input("> ")

    res = 9912
    if choix == "1" and 1 not in choix_deja_effectues:
        print("""Tu fracasses la porte sans aucune hésitation. Tu sais bien que la porte est déjà ouverte, mais tu es tellement énervée d’avoir traversé toutes ces épreuves, tout ça pour retourner directement dans ta cellule. Bizarrement, malgré la puissance de ton coup, la porte ne bouge pas. """)
        choix_deja_effectues.append(1)
    elif choix == "2" and 2 not in choix_deja_effectues:
        print("""Tu te précipites devant la porte, tu te penches, tu récupères le morceau de métal que tu avais abandonné ici à ton réveil, et tu essayes de crocheter la porte. Cependant lorsque tu mets ta main face à la poignée, le trou de la serrure n’est plus là. Tu es pourtant sûr(e) de l’avoir vu en partant.""")
        choix_deja_effectues.append(2)
    elif choix == "3" and 3 not in choix_deja_effectues:
        print("""Tu ne perds pas de temps, tu vas devant la porte et ta main va vers la poignée, presque machinalement. Tu sais pertinemment que la porte est ouverte, tu l’as vu tout à l’heure, et c’est même ce qui t’a permis de sortir, mais là, rien. Tu secoues la poignée, tu la tournes dans tous les sens mais rien n’y fait, la porte n’est plus ouverte. """)
        choix_deja_effectues.append(3)
    elif not abandon:
        print("Choix invalide!")
    
    if abandon:
        print(""" Tu n’as plus aucun espoir, tu avais une chance de t’échapper, mais tu l’as gâchée. Tu ne peux plus rien faire, tu n’as plus d’autre choix que de rester ici indéfiniment. """)
        res = -1
    



    return res