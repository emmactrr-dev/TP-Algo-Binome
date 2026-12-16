def page99015(game_state: dict) -> int:
    res : int = -2

    print("""Ce couloir s’assombrit au fur et à mesure que tu avances. Il semble qu’il n’y ait rien ni personne, aucun indice, aucune aide. Tu continues, soudain tu arrives dans un cul-de-sac, mais il y a une porte à ta gauche. Tu n’as pas d’autre choix que d’aller voir ce qui s’y passe, et quand tu entrouvres la porte, tu peux voir une entité, qui a une carrure humaine, très mince, et qui est BIEN plus grande qu’un humain lambda. Il ressemblait à un jouet d'enfant géant qui aurait pris vie dans un cauchemar, drapé de couleurs primaires si vives qu'elles en faisaient mal aux yeux Il se trouve au milieu d’une salle rose pâle, qui ressemble à une chambre pour enfants. L’entité reste stoïque, et elle est de profil. Son corps est coloré avec les trois couleurs primaires, tu n’avais jamais vu ça auparavant. Que décides-tu de faire ?""")

    print("1- Combattre . 2- Retourner en arrière . 3. Essayer de le contourner")

    choix : str = input("> ")

    if choix == "1":
        print("Tu décides de le combattre")
        res = 9903
    elif choix == "2":
        print("Tu rebrousses chemin, peut-être vaut mieux essayer un autre chemin?")
        res = 9901
    elif choix == "3":
        res = 9905
    else:
        print("Choix invalide")
        res = 99015

    return res