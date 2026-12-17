from random import randint
from random import shuffle
from ASCII.ascii_fils import ascii_fils
def page2312(game_state: dict) -> int:
    res : int = -2

    ascii_fils()

    print("""Tu te retrouves désormais dans une salle entièrement métallique et minuscule, qui contient seulement une énorme porte, avec quatre petits fils à la droite de la poignée : jaune, bleu, rouge et vert. “La porte ne peut pas être ouverte tant que tu ne coupes pas le bon fil”, indique une voix robotique à ton arrivée. Tu es surpris(e), et tu découvres que la salle contient également une enceinte murale. Au moins la mission est claire, tu dois trouver quel fil couper pour pouvoir t’échapper d’ici. Il y a un petit écran au-dessus de la porte, qui affiche quatre phrases, des indices pour t’aider à faire le bon choix, et un nombre qui correspond au “numéro de série” du boîtier. Les phrases sont : 
Si le numéro de série est pair, ne coupez pas le fil rouge.
Le fil bleu ne doit être coupé que s’il se trouve tout en bas. (position 4)
Ne coupez jamais le fil vert s’il est à côté du fil jaune.
Ne coupez le fil jaune que si le numéro de série est divisible par 3
Si aucun des autres fils ne convient, coupez le premier fil tout en haut. (position 1)""")

    num_serie: str = str(randint(0,1000000))
    num_serie = num_serie.rjust(7, "0") # on met des 0 a gauche pour faire joli (afin que num_serie soit de longueur 7)

    print("")
    print("Numéro de série:", num_serie)
    
    fils : list = ["R", "B", "V", "J"]
    couleurs: dict = {"R" : "91m", "B" : "96m", "V" : "92m", "J" : "93m"}
    shuffle(fils)
  
    print("Fils:")
    for i in range(4):
        print("\033[" + couleurs[fils[i]] + "-"*24 + " {" + fils[i] + "}" + "\033[00m")

    print("Quel fil coupes-tu?")

    choix: str = "X"

    while not choix.isdigit() or not (1 <= int(choix) <= 4):
        choix = input("[1-4] >>")

    index : int = int(choix) - 1

    perdu : bool = False
    
    # On teste les règles 1-4 sur le fil coupé
    perdu = test_fils(fils, num_serie, index)

    regle_4_brisee: bool = False
    for i in range(4):
        if i != index and test_fils(fils, num_serie, i):
            regle_4_brisee = True
    
    # Regle 5: si le fil est incorrect mais aucun autre ne fonctionne: Le joueur gagne
    if not regle_4_brisee and i == 0: 
        perdu = False


    if perdu:
        res = -1
    else:
        res = 2313

    return res

def test_fils(fils: list, num_serie: str, i: int) -> bool:
    """
    Paramètres:
        fils: list de str > la liste de fils, chacun l'initiale d'une couleur : R/B/V/J
        num_serie: str > le numéro de série
        i: int > l'indice du fil coupé
    Renvoie:
        perdu: bool > si le fil brise une des règles
    """
    perdu: bool = False
    # Regle 1: Rouge doit pas être coupé si le num serie est pair
    if fils[i] == "R" and int(num_serie) % 2 == 0:
        perdu = True
    # Regle 2: Bleu ne doit pas etre coupé si ce n'est pas le dernier fil
    if fils[i] == "B" and i != 3: 
        perdu = True
    # Regle 3, on évite les erreurs en utilisant min & max (l'indice reste entre 0 et 4; 
    # si i + 1 > 3 alors i = 3 donc on regarde juste si le fil qu'on a choisi est jaune (or il est vert) 
    # donc c'est faux et tout va bien dans le meilleur des mondes)
    if fils[i] == "V" and fils[max(0,i-1)] == "J" and fils[min(3, i+1)] == "J": 
        perdu = True

    # Regle 4: Jaune doit être coupé que si num serie est div par 3
    if fils[i] == "J" and int(num_serie) % 3 != 0:
        perdu = True

    return perdu
