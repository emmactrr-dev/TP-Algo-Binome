"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import combat_dragon
"""
from OUTILS.divers import prendre_degats
from random import random, shuffle, randint

def combat(game_state: dict, monstre: dict) -> bool:
    """
    Combat générique entre le héros et un monstre.

    game_state : le dictionnaire du jeu
    monstre   : un dictionnaire avec les clés "nom", "pv" et "attaque", "chance attaque puissante", "mult attaque puissante" 

    Retourne True si le héros gagne, False s'il perd.
    Les points de vie du héros perdus pendant le combat sont retirés
    de gameState["pv"].
    """
    res: bool = False

    recharge_atk_puissante : int = 0
    degats_attaque_joueur : int = game_state["attaque"] + game_state["degats bonus"]

    while game_state["pv"] > 0 and monstre["pv"] > 0:
        print("PV", game_state["nom"], ":", game_state["pv"], "| PV", monstre["nom"], ":", monstre["pv"]) # on affiche la vie des deux

        degats_attaque_monstre : bool = monstre["attaque"]
        if random() <= monstre["chance attaque puissante"]:
            print(monstre["nom"], "semble préparer une grosse attaque")
            degats_attaque_monstre = int(degats_attaque_monstre * monstre["mult attaque puissante"])


        print("1- Attaque puissante (Dispo dans ", recharge_atk_puissante," tours) . 2- Attaque normale . 3- Defense")
        choix : str = input("> ")


        if choix == "1" and recharge_atk_puissante == 0:
            print("Grosse attaque")
            print("Dégâts:", prendre_degats(monstre, int(2*degats_attaque_joueur), False))
            recharge_atk_puissante = 2 # on ne peut plus utiliser l'attaque avant 2 tours

            print(monstre["nom"], "t'attaque")
            print("Dégâts:", prendre_degats(game_state, degats_attaque_monstre, False))
        elif choix == "2":
            print("Tu attaques!")
            print("Dégâts:", prendre_degats(monstre, degats_attaque_joueur, False))
            
            print(monstre["nom"], "t'attaque")
            print("Dégâts:", prendre_degats(game_state, degats_attaque_monstre, False))
        elif choix == "3":
            print("Tu bloques le coup de", monstre["nom"], "!")
        
            print(monstre["nom"], "t'attaque")
            print("Dégâts:", prendre_degats(game_state, degats_attaque_monstre // 2, False))
            # On "double" la défense en le divisant par 2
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


# On simule une partie de dé, mais on triche par rapport à la chance du joueur
def partie_des(game_state : dict) -> bool:
    gagne : bool = False

    choix : str = ""
    while choix not in ["1", "2"]:
        choix = input("1: Pair . 2: Impair. >")

    print("Le gobelet se lève, dedans tu vois les dès. Leur somme...")

    if game_state["competences"]["CHANCE"] == 3:
        gagne = True
    elif game_state["competences"]["CHANCE"] == 2:
        gagne = random() >= 0.5 # 50% chance de gagner
    else:
        gagne = random() >= 0.99

    # parite: 0 => pair et 1 => impair
    if gagne:
        parite : int = int(choix) - 1 # 2 devient 1 et 1 devient 0 : on inverse la parite
    else:
        parite : int = int(choix) % 2 # même parité mais 2 devient 0
    print(randint(1,6)*2 - parite) # on triche pour qu'il soit de la parité qu'on veut (afin que le joueur perde ou gagne)

    return gagne
    
