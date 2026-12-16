def page23021(game_state: dict) -> int: # piece 2302 allumée
    res : int = -2

    print("")
    
    print("""Tu appuies sur le bouton de ta lampe pour allumer la pièce, et face à toi se trouve
une entité encore inconnue jusque-là. Une sorte de dinosaure sur deux pattes, qui te
semble immense, et cela te fait paniquer, tu ne sais pas quoi faire, tu es tétanisé(e).
Tu le vois être à la recherche de quelque chose, il se tourne vers toi. Tu te dis que
c’est la fin, cependant il ne réagit pas à ta présence. Il t’a entendu mais il ne t’a pas
vu.""")

    print("1. Avance . 2. Retourne sur tes pas")
    choix : str = input("> ")

    if choix == "1":
        print("""Tu t’es avancé(e), et il a senti ta présence, tu es devenu(e) son goûter,
ciao la liberté.""")
        res = -2

    else:
        print("""Tu comprends que tu as encore une chance de survie, mais pour y
arriver il faut fuir le plus rapidement possible d’ici, avant que le monstre ne ressente
ta présence. Tu te mets donc à cavaler, et une fois de retour dans le couloir, tu te
sens enfin moins stressé(e) qu’avant.""")
        res = 2300
    

    return res