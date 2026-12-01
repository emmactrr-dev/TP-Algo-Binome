"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import combat_dragon
"""


from pickletools import read_unicodestring1
from OUTILS.divers import prendre_degats
from random import random, shuffle

def combat(game_state: dict, monstre: dict) -> bool:
    """
    Combat générique entre le héros et un monstre.

    gameState : le dictionnaire du jeu (contient "pv" et "force" du héros)
    monstre   : un dictionnaire avec les clés "nom", "pv" et "force"

    Retourne True si le héros gagne, False s'il perd.
    Les points de vie du héros perdus pendant le combat sont retirés
    de gameState["vie"].
    """
    res: bool = False

    recharge_atk_puissante : int = 0

    while game_state["pv"] > 0 and monstre["pv"] > 0:
        print("PV", game_state["nom"], ":", game_state["pv"], "| PV", monstre["nom"], ":", monstre["pv"])

        mult_attaque_monstre : bool = 1
        if random() <= monstre["chance attaque puissante"]:
            print(monstre["nom"], "va te niquer ta race")
            attaque_puissante = monstre["mult attaque puissante"]


        print("1- Attaque puissante (Dispo dans ", recharge_atk_puissante," tours) . 2- Attaque normale . 3- Defense")
        choix : str = input("> ")


        if choix == "1" and recharge_atk_puissante == 0:
            print("Grosse attaque")
            print("Dégâts:", prendre_degats(monstre, int(1.5*game_state["attaque"]), False))
            recharge_atk_puissante = 2

            print(monstre["nom"], "t'attaque")
            print("Dégâts:", prendre_degats(game_state, monstre["attaque"]*mult_attaque_monstre, False))
        elif choix == "2":
            print("Tu attaques le dragon!")
            print("Dégâts:", prendre_degats(monstre, game_state["attaque"], False))
            
            print(monstre["nom"], "t'attaque")
            print("Dégâts:", prendre_degats(game_state, monstre["attaque"]*mult_attaque_monstre, False))
        elif choix == "3":
            print("Tu bloques le coup du dragon!")
        
            print(monstre["nom"], "t'attaque")
            print("Dégâts:", prendre_degats(game_state, monstre["attaque"]*mult_attaque_monstre - game_state["defense"], False))
            # On "double" la défense en l'enlevant 2 fois aux dégats du monstre
        else:
            print("Choix invalide!")
            recharge_atk_puissante = recharge_atk_puissante + 1 # éviter la recharge quand le choix est invalide

        recharge_atk_puissante = max(0, recharge_atk_puissante - 1)

        print("")


    res = game_state["pv"] > 0


    return res


def combat_dragon(gameState: dict) -> bool:
    """Combat contre un dragon. Retourne True si le héros gagne."""
    monstre: dict = {"nom": "dragon", "vie": 20, "force": 4}
    res: bool = combat(gameState, monstre)
    return res


def combat_orc(gameState: dict) -> bool:
    """Combat contre un orc. Retourne True si le héros gagne."""
    monstre: dict = {"nom": "orc", "vie": 8, "force": 2}
    res: bool = combat(gameState, monstre)
    return res


def creer_paquet():
    paquet : list = []
    for v in range(7,15):
        for c in range(4):
            paquet.append(v)
    return paquet

def partie_bataille(game_state: dict):
    gagne : bool = False

    paquet : list = creer_paquet()
    shuffle(paquet)

    paquet_joueur1: list = []
    paquet_joueur2: list = []

    for i in range(len(paquet) // 2):
        #simule chance
        carte : int = paquet.pop()
        p:float = random()

        chance : int = game_state["competences"]["CHANCE"]
        # Chance = 1 : 0%, Chance = 2 : 12.5%, Chance = 3 : 25%
        while p <= (0.125 * (chance - 1)) and carte < 11:
            paquet.insert(0, carte)
            carte = paquet.pop()
            p = random()
        paquet_joueur1.append(carte)

        # lui pas de chance

        paquet_joueur2.append(paquet.pop())
    
    i : int = 0
    while len(paquet_joueur1) > 0 and len(paquet_joueur2) > 0:
        resultat_tour : tuple = tour_bataille(paquet_joueur1, paquet_joueur2)
        i = i + 1
        print(i)


        mise : list = resultat_tour[0]
        gagnant: int = resultat_tour[1]
        
        shuffle(mise)

        if gagnant == 1:
            paquet_joueur1 = mise + paquet_joueur1 
        else:
            paquet_joueur2 = mise + paquet_joueur2

        print("")

    if len(paquet_joueur2) == 0: # ennemi perd => joueur gagne
        gagne = True


def tour_bataille(paquet1: list, paquet2: list) -> tuple:
    res: tuple = tuple()
    gagnant : int = 0


    carte1 : int = paquet1.pop()

    carte2 : int = paquet2.pop()

    mise: list = [carte1, carte2]

    if carte1 > carte2: # 1 gagnant
        gagnant = 1
    elif carte1 == carte2:
        if len(paquet1) <= 1:#On élimine si pas assez de cartes pour effectuer la bataille
            gagnant = 2
            paquet1.clear()
            print(paquet1)
        elif len(paquet2) <= 1:# ^^^^
            gagnant = 1
            paquet2.clear()
            print(paquet2)
        else: # sinon on pose chacun une carte et ensuite tour additionnel
            mise.append(paquet1.pop())
            mise.append(paquet2.pop())

            tour_additionnel: tuple = tour_bataille(paquet1, paquet2)
            mise = mise + tour_additionnel[0]

            gagnant :int = tour_additionnel[1]
    else: # 2 gagnant
        gagnant = 2

    res = (mise,gagnant)
    return res # ([8,12,11,10], 2)



def afficher_carte(carte : int) -> None:
    res : None = None
    
    nom_cartes : dict = {11: "Valet", 12: "Dame", 13: "Roi", 14: "As"}

    valeur : str = ""
    if carte in nom_cartes:
        valeur = nom_cartes[carte]
    else:
        valeur = str(carte)
            
    print(valeur)


    return res