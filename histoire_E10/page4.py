from ASCII.ascii_trois_portes import ascii_trois_portes
def page4(game_state:dict)->int:
    res : int = -2

    print("")

    print("""Tu as enfin passé ce ravin de serpents,
tu peux maintenant passer à la suite de ton
périple. Tu quittes donc cette pièce sombre et froide. Une fois la porte fermée
derrière toi, tu te sens soulagé(e), cette épreuve n’était pas des plus faciles, et ce
n’est que le début. Désormais, tu te trouves dans un couloir étroit, et il y a trois
portes devant toi. Sur chacune des portes se trouve une petite étiquette : sur la
première, tu peux y lire “FORCE”, sur la deuxième “CHANCE”, et enfin sur la
troisième “INTELLIGENCE”. Il n’y a que ça, et une torche qui éclaire le couloir. Tu
n’as pas de temps à perdre, cela fait sûrement un moment maintenant que tu as
quitté ta cellule, en réalité tu n’en as aucune idée, mais tu es persuadé(e) que si
quelqu’un te surveillait, cette personne a dû remarquer que tu t’étais sauvé(e). Tu
n’as donc pas le temps, ni même l’énergie, d’explorer les trois espaces qui se
trouvent derrière chaque porte. Tu dois te décider, que choisis-tu ?""")

    ascii_trois_portes()

    print("1 - Force . 2 - Chance . 3 - Intelligence . 4 - Tu prends la torche")

    choix: str = input("> ")

    if choix == "1":
        res = 9 
    elif choix == "2":
        res = 10
    elif choix == "3":
        res = 11
    elif choix == "4" and "torche" not in game_state["inventaire"]:
        print("""Tu as peur que les pièces que tu es sur le point d’explorer soient aussi
sombres que ce couloir. Cela risque de te compliquer la tâche, surtout si tu es en
recherche d’objets en particulier. Tu prends donc la torche avec toi, tu es
convaincu(e) qu’elle te sera fort utile. La torche est ajoutée à ton inventaire.""")
        game_state["inventaire"].append("torche")
        res = 4
    else:
        print("Choix Invalide!")
        res = 4

    return res
