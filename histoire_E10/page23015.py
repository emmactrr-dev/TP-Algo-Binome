def page23015(game_state: dict) -> int:
    res : int = -2

    print("")
    
    game_state["piece 2301 cherchee"] = True

    print("")

    objet_trouve : str = ""
    if game_state["competences"]["INTELLIGENCE"] == 2:
        objet_trouve = "une lampe torche"
    else:
        objet_trouve = "un petit poulet en plastique"


    print("""Tu sens que tu n’es pas à l’aise ici, ton stress augmente
considérablement, mais tu restes persuadé(e) que tu vas trouver quelque chose qui
va t’aider par la suite. Tu te mets donc à ouvrir tous les tiroirs des étagères un par
un, dans l’espoir de trouver une aide. Après avoir cherché dans toutes les étagères
de droite, et n’avoir trouvé rien d’autre que de vieux papiers dont l’encre s’est
effacée, et de vieux objets abimés, tu passes à la rangée et gauche. Très vite, tu
obtiens """ + objet_trouve + """.
Que choisis-tu de faire maintenant : retourner dans le couloir ou suivre le chemin
donné par la nouvelle porte ?""")

    # si intelligence est HAUTE (utilisée pour venir ici par le passage secret) on donne la lampe torche, sinon le poulet
    if game_state["competences"]["INTELLIGENCE"] == 3:
        game_state["inventaire"].append("lampe torche")
    else:
        game_state["inventaire"].append("poulet")
    
    res = 2301

    return res
