from ASCII.ascii_trappe import ascii_trappe
from ASCII.ascii_dague import ascii_dague
def page7(game_state : dict) -> int:
    res : int = -2

    print("")

    print("""Malgré ta panique vis-à-vis des serpents, tu
prends le temps d’observer les alentours en espérant trouver quelque chose qui
pourrait t’aider. """)
    print("")
    print("""Tu te faufiles sans trop de difficulté dans la trappe, et elle te
conduit directement dans une nouvelle pièce, qui ressemble étrangement à un
bureau abandonné. La salle est poussiéreuse et n’est pas complètement vide,
contrairement à tous les autres lieux que tu as exploré jusque-là. Tu décides de
fouiller un peu, dans l’espoir de trouver un objet qui pourrait t’aider face à ces
serpents. Après avoir observé longuement chaque recoin de cette pièce, tu trouves
une dague, qui était cachée dans un des murs de la pièce, et tu décides de la
conserver, elle pourra toujours t’être utile.""")
    print("")
    
    ascii_dague()

    print("La dague est ajoutée à ton inventaire.")
    game_state["inventaire"].append("dague")
    game_state["degats bonus"] = max(game_state["degats bonus"], 2)
    game_state["piece 2 cherchée"] = True

    intelligence : int = game_state["competences"]["INTELLIGENCE"]

    if intelligence == 3:
        print("""Étant donné que tu as trouvé un objet précieux dans un mur, tu décides de vérifier
tous les autres murs de la pièce, dans l’espoir de trouver une autre aide. Tu passes
ta main sous le papier peint abîmé, et très vite, tu sens une surface froide, dont la
matière est différente de celle ressentie auparavant. Tu ne perds pas de temps, tu
arraches le papier peint du mieux que tu peux pour voir ce qui se cache dans le mur,
et devant toi se trouve une autre trappe, similaire à celle que tu as empruntée pour
atterrir ici. Tu hésites à nouveau, est-ce le bon chemin à emprunter ? [Y/N]""")

        ascii_trappe()

        choix : str = input("> ").upper()

        if choix == "Y":
            print("""Tu hésites, mais et si l’espace qui se cache derrière contient de
précieux éléments qui te permettront de t’enfuir d’ici, ou encore mieux, et si la liberté
se trouvait directement là ? Ton choix est fait, tu oublies le ravin de serpents, et tu te
concentres sur ton nouveau chemin, tout en n’oubliant pas ton objectif : te sauver
d’ici.""")
            res = 8
        else:
            print("""Tu n’oublies pas ton objectif, et tu es sûr(e) que suivre le chemin
de cette trappe ne te mènera pas à la sortie, tu décides donc de simplement prendre
la dague, et de retourner au ravin rempli de serpents, que tu réussis à traverser sans
problème grâce à ton arme. Tu parviens donc à continuer ton aventure.""")
            res = 2

    else:

        res = 2

    return res
