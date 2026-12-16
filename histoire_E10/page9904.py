from OUTILS.divers import prendre_degats
from time import sleep
from ASCII.ascii_coffre import ascii_coffre
def page9904(game_state: dict) -> int:
    res : int = -2

    ascii_coffre()

    if game_state["a battu colorman"]:
        texte_combat : str = ", désormais abimée et salie par le combat qui vient de se produire"
    else:
        texte_combat : str = ""

    print("""Tu vérifies s’il n’y a pas d’autres potentielles menaces dans la pièce, mais rien. Tu observes alors la chambre dans laquelle tu te trouves""" + texte_combat +""". Devant le lit, tu peux voir un coffre en bois, avec une petite chaîne qui l’entoure. Tu t’avances vers celui-ci dans l’espoir de trouver de l’aide, cependant il est fermé. Comment veux-tu agir ?""")

    print("Comment l'ouvres-tu?")
    if "dague" in game_state["inventaire"]:
        print("'DAGUE': Tu utilises la dague pour le crocheter.")
    if "torche" in game_state["inventaire"]:
        print("'TORCHE': Tu utilises la torche pour le brûler.") 

    print("1: T'essayes de casser la serrure avec ta force . 2: Tu essayes de trouver le digicode")
    choix : str = input("> ").upper()


    if choix == "1":
        if game_state["competences"]["FORCE"] == 3:
            print("Tu petes le coffre en un coup")
            res = 9907
        elif game_state["competences"]["FORCE"] == 2:
            print("Tu arrives a casser le coffre mais tu fais mal a la main")
            prendre_degats(game_state, 5, True)
            pv : int = game_state["pv"]           
            if pv <= 0:
                res = -2
            else:
                res = 9904
        elif game_state["competences"]["FORCE"] == 1:
            print("Tu te DETRUIS le bras sur le bois")
            prendre_degats(game_state, 15)
            pv : int = game_state["pv"]           
            if pv <= 0:
                res = -2
            else:
                res = 9904
    elif choix == "2":
        print("Entre le code à 3 chiffres.")
        code_joueur : str = ""
        code_secret : str = "425"
        abandon : bool = False
        
        while code_joueur != code_secret and not abandon: 
            print("")
            print("Entre le code ou 'ABANDON' pour arrêter")
            code_joueur = input("> ").upper()
            if code_joueur == "ABANDON":
                abandon = True
            elif not code_joueur.isdigit() or len(code_joueur) > 3:
                print("Choix Invalide! \n")
            else:
                if len(code_joueur) < 3:
                    code_joueur = "0" * (3-len(code_joueur)) + code_joueur
                
                if code_joueur < code_secret:
                    print("Plus grand!")
                
                if code_joueur > code_secret:
                    print("Plus petit!")
        if abandon:
            res = 9904
        else:
            #ouvre coffre
            res = 9907
    elif choix == "DAGUE" and "dague" in game_state["inventaire"]:
        if game_state["a battu colorman"]: # si le joueur s'est battu, on ajoute un petit texte décrivant sa dague
            texte_combat: str = ", un peu abimée par le combat, mais toujours fonctionnelle,"
        else:
            texte_combat: str = ""
        print("""Tu sors ta dague """+ texte_combat + """pour casser la chaîne du coffre.""")
        res = 9907
    elif choix == "TORCHE" and "torche" in game_state["inventaire"]:
        print("""Tu essayes d’utiliser ta torche pour ouvrir le coffre, mais étant en
bois, le coffre commence à prendre feu. Heureusement, le contenu du coffre est
resté quasiment intact.""")
        res = 9907
    else: 
        print("Choix Invalide!")
        res = 9904

    return res