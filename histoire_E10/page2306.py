from ASCII.ascii_festin import ascii_festin
def page2306(game_state:dict) -> int:
    res : int = -2

    print("")

    ascii_festin()

    print("""Tu choisis de t’avancer dans le couloir à ta droite. Il est beaucoup plus court que
celui que tu as traversé précédemment, et il te conduit dans une nouvelle pièce, qui
à l’air d’être une salle à manger. Tu peux y voir une grande table, avec vaisselle,
couverts, et énormément de nourriture préparée. Cela fait un moment que tu n’as
pas mangé, et tu commences à le ressentir. La salle avait l’air de t’attendre on dirait
bien... Malgré tout il faut quand même se méfier, tu ne sais pas qui a organisé tout
cela. Veux-tu manger les plats présents sur la table ?""")

    choix : str = input("Y/N >").upper()

    if choix == "Y":
        res = 2307
    elif choix == "N":
        res = 2308
    else:
        print("Choix invalide!")
        res = 2306

    return res