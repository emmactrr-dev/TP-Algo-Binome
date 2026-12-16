def page9905(game_state: dict) -> int:
    res : int = -2

    print("")

    print("""Tu ne préfères pas te battre avec lui, ce qui est compréhensible, mais tu ne veux pas non plus faire demi-tour tout de suite, quelque chose d’intéressant pourrait se cacher ici. Tu as eu raison d’attendre finalement, car tu arrives à apercevoir une poignée qui dépasse du mur. Tu essayes de te déplacer silencieusement vers ta découverte pour ne pas te faire entendre par le monstre. Lorsque tu arrives devant, tu tournes la poignée, et tu sens que le mur s’ouvre légèrement. Tu te glisses dans l’ouverture, et cela te fait entrer dans un mini tunnel, très étroit et sombre, mais qui semble sécurisé.""")

    if "armure" in game_state["inventaire"]:
        print("""Tu étais quasiment entré(e) dans le tuner, cependant au dernier moment, ton armure a claqué contre le mur, et tu n’as pas eu le temps de te cacher que le monstre est arrivé, et ne t’a pas lâché…""")
        res = -1
    else:
        print("Tu arrives à te faufiler, et à arriver dans la pièce derrière lui.")
        if game_state["coffre ouvert"]:
            res = 9906
        else:
            res = 9904

    return res