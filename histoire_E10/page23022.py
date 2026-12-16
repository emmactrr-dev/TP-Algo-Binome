def page23022(game_state: dict) -> int:
    res : int = -2

    print("")
    
    print("""Tu as peur, tu ne sais pas à quoi t’attendre ici, que choisis-tu de faire ?""")

    # piece sombre
    print("1. Parler . 2. Repartir en arriere. 3. Avancer")
    choix : str = input("> ")

    if choix == "1":
       
        print("""“Il y a quelqu’un ?” Personne ne répond. Tu entends du
mouvement au loin, tu prends peur. Tu ne veux tout de même pas aller explorer plus
loin dans la salle alors que tu n’y vois absolument rien. Tu entends des échos de
voix, les mêmes que ceux que tu avais entendus lorsque tu étais dans le couloir. Tu
n’es pas serein(e).""")
        
        res = 23022 # cas de base, sauf si poulet lance
        if "poulet" in game_state["inventaire"]:
            lance_le_poulet : str = input("Souhaites-tu lancer le poulet ? Y/N > ").upper()
            
            if lance_le_poulet == "Y":
                print("""Tu lances le poulet, et cela te permet de faire diversion pour aller dans le
fond de la salle, et tu y vois une nouvelle porte, que tu traverses sans réfléchir.""")
                res = 23023
            
    elif choix == "2":
        print("""Tu ne veux pas t’aventurer dans un espace à l’aveugle, tu
décides alors de retourner dans le couloir, et d’aller ailleurs.""")
        res = 2300

    elif choix == "3":
        print("""Tu choisis d’aller explorer les profondeurs de la pièce,
cependant, tu n’as même pas le temps de faire 5 mètres que tu te fais tuer
instantanément, sans savoir comment.""")
        res = -1
    else:
        print("Choix invalide!")
        res = 23022


    return res