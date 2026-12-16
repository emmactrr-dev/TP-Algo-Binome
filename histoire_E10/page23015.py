def page23015(game_state: dict) -> int:
    res : int = -2

    game_state["a cherché piece 2301"] = True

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
    # on sait que force = 3: il reste soit INTELLIGENCE soit CHANCE pour être à 2
    if game_state["competences"]["INTELLIGENCE"] == 2:
        game_state["inventaire"].append("lampe torche")
    else:
        game_state["inventaire"].append("poulet")
    
    res = 2301
