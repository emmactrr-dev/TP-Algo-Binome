liste_competences : list = ["FORCE", "INTELLIGENCE", "CHANCE"]

def menu() -> dict:
    game_state : dict = {}

    print("Bonjour chère camarade.")
    print("Quel est ton nom?")
    nom : str = input("> ")
    
    print("""Tu vas devoir choisir parmi 3 compétences, celle que tu veux maîtriser le plus, la
compétence haute, celle dont tu veux les bases, la compétence moyenne, et enfin la
dernière, la compétence basse, c’est-à-dire celle qui te réussit le moins.
Les 3 compétences sont : la chance, l’intelligence et la force. Ton choix de
compétence va directement influencer ton histoire, et les potentiels choix et items
que tu pourras trouver.""")

    competences : dict = {}

    print("")

    # COMPETENCE HAUTE

    reponse_acceptee : bool = False
    indice_haute : int = choix_competence("HAUTE", competences)

    competence_haute : str = liste_competences[indice_haute]
    competences[competence_haute] = 3 

    print("")

    # COMPETENCE MOYENNE

    reponse_acceptee = False
    indice_moyenne : int = choix_competence("MOYENNE", competences)

    competence_moyenne : str = liste_competences[indice_moyenne]
    competences[competence_moyenne] = 2 

    print("")

    # COMPETENCE BASSE

    reponse_acceptee = False
    indice_bas : int = choix_competence("BASSE", competences)

    competence_basse : str = liste_competences[indice_bas]
    competences[competence_basse] = 1

    # ON CREE LE GAME STATE

    game_state = {
        "nom" : nom, 
        "pv" : 20,
        "defense" : 0,
        "attaque" : 2 * competences["FORCE"],
        "degats bonus" : 0,
        "competences" : competences,
        
        "inventaire" : [],
        "choix_fin_cellule" : [],
        "a saute pdt piece 2": False,
        "piece 2301 cherchee" : False,
        "piece 2 cherchée" : False,
        "carte" : False,
        "a battu colorman": False,
        "coffre ouvert" : False,
    }

    return game_state

def choix_competence(niveau_competence : str, competences : dict) -> int:
    res : int = -1
    while res == -1:
        print("Quelle est ta compétence", niveau_competence)
        print("0 - FORCE . 1 - INTELLIGENCE . 2 - CHANCE")
        choix : str = input("> ")

        if choix.isdigit() and int(choix) in [0,1,2] and liste_competences[int(choix)] not in competences:
            res = int(choix)
        else:
            print("Réponse Invalide!")
            print("")

    return res
    