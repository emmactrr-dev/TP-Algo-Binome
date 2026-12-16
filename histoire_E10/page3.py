from ASCII.ascii_armure import ascii_armure
def page3(game_state: dict) -> int:
    print("")
    
    res : int = -2
    
    print("""Grâce à ta force, tu as réussi à atterrir ici. Tu es dans une pièce très spacieuse, avec
énormément de fenêtres. Le lieu est vide, il n’y a qu’une seule chose : une armure
en métal, légèrement abimée, certes, mais toujours utilisable. Après le peu
d'épreuves que tu as vécu, une protection comme celle-ci serait idéale, mais vu son
poids, elle risque aussi de potentiellement te ralentir dans ton périple.""")

    ascii_armure()

    print("1- Tu l'équipes   2- Tu la laisses et tu continues ton chemin")

    choix : str = input("> ")
    
    if choix == "1":
        print("""Tu enfiles l’armure, elle te va parfaitement, et grâce à elle, tu te sens
plus en confiance face aux potentielles épreuves qui t’attendent.""")
        print("DEF :", game_state["defense"], "->", game_state["defense"] + 2)
        game_state["defense"] = game_state["defense"] + 2
        game_state["inventaire"].append("armure")
        res = 5
    elif choix == 2:
        print("""Tu prends l’armure dans tes mains, cependant, tu es persuadée
qu’elle ne se sera en aucun cas bénéfique, tu décides alors de la reposer là où elle
était.""")
        res = 5
    else:
        print("Choix invalide!")
        res = 3

    return res
    