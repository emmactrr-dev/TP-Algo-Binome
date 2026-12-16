def page9907(game_state: dict) -> int:
    res : int = -2

    print("")
    print("""Bravo tu as réussi à ouvrir le coffre, tu peux donc récupérer les items qui y étaient contenus ! Tu as pû récupérer de l’eau d'amande et une mini pelle. Tu n’es pas convaincu(e) de l’utilité des objets, mais tu les prends quand même, au cas où. Tu trouves aussi une perruque de cheveux longs, lisses et orange fluo, avec une étiquette indiquant “Wig du J”. Quelle déception en vrai, mais bon, on va faire avec hein :/ Tu te penches devant le coffre, et tu vois un petit bout de bois qui dépasse du coffre, tu essayes de l’attraper mais tu sens que c’est lourd Tu te penches au-dessus, et tu vois qu’il y a littéralement un gouffre qui se situe sous le coffre, et qu’il contient le petit morceau de bois, qui est en réalité une énorme planche. Cela pourrait être utile donc tu la prends avec toi.""")
    
    game_state["coffre ouvert"] = True
 
    game_state["inventaire"].append("Eau d'amande")
    game_state["inventaire"].append("Pelle")
    game_state["degats bonus"] = max(game_state["degats bonus"], 4)
    game_state["inventaire"].append("Wig du J")
    game_state["inventaire"].append("planche")

    res = 9906

    return res

