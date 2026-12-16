def page9920(game_state: dict) -> int:
    res : int = -2

    print("""Tu traverses la porte de sortie, et tu arrives dans un minuscule placard, qui contient une échelle qui semble être le chemin pour continuer ta recherche. Tu grimes sans trop de difficulté, et désormais, tu es à l’extérieur, mais malheureusement pour toi, toujours dans le donjon. Tu es sur une immense terrasse, et il fait sombre. La seule source de lumière provient d’un pont qui est à ta droite. Tu t’avances, car il n’y a rien d’autre de toute manière, et tu te postes devant le début du pont. Il est fait de cordes et de vieilles planches de bois. Il ne semble clairement pas stable, mais de l’autre côté, tu arrives à discerner une présence. Sous le pont, il y a une énorme flaque de lave, et un vide intersidéral : tu ne peux PAS tomber. D’un coup, tu entends une voix humaine t’appeler, tu ne distingues pas ce qu’elle dit mais tu as la confirmation qu’il y a quelqu’un là-bas. Tu n’es toujours pas certain(e) de vouloir passer par ce chemin, ce n’est pas sans risque. Où veux-tu aller ? """)

    print("1- Repartir en arrière . 2- Traverser le pont")

    choix : str = input("> ")

    if choix == "1":
        if game_state["coffre ouvert"]:
            res = 9906
        else:
            res = 9904
    elif choix == "2":
        res = 9921
    else:
        print("Choix invalide!")
        res = 9920

    return res