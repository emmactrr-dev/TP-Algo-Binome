
from OUTILS.divers import prendre_degats
from ASCII.ascii_porte import ascii_porte

def page1(game_state: dict) -> int:
    res : int = -2

    print("")

    ascii_porte()

    print("""Tu ouvres les yeux sur une salle vide, froide et sombre. Tu te lèves péniblement,
autour de toi, il n’y a quasiment rien : un morceau de verre, et une petite tige de
métal. Tu regardes ton reflet dans une flaque d’eau qui se trouve à tes pieds. Tes
vêtements sont troués, ton visage est légèrement ensanglanté. Tu ne sais pas ou tu
te trouves, tu peines à te souvenir comment tu es arrivé(e) ici. La dernière chose
dont tu te rappelles est d’avoir été attrapé et emmené de force, mais tu n’as pas eu
le temps de voir le visage de cet individu. Tu trouves un petit bout de papier, avec un
message écrit dessus, il t’est destiné. “Tu ne pourras jamais sortir d’ici, tu es
maintenu prisonnier. Si tu oses essayer de sortir, courage à toi, le pire t’attends
dehors.”
Ton objectif principal est de sortir d’ici vivant(e), et tu dois y arriver à tout prix.""")

    print("Une porte est devant toi, que fais-tu?")

    if game_state["competences"]["INTELLIGENCE"] == 3:
        print("1- Essayer de défoncer la porte . 2- Essayer de crocheter la porte. 3- Essayer d'ouvrir la porte")

    else: ### PAS ASSEZ INTELLIGENT 
        print("1- Essayer de défoncer la porte . 2- Essayer de crocheter la porte.")

    choix : str = input("> ")
    

    if choix == "1":
        print("""
        Elle était déjà ouverte, tu n’avais pas besoin d’utiliser le peu d’énergie
qui te reste pour faire ce choix, n’oublie pas que n’est que le début. Cette décision
t’as fait prendre un point de dégât, fais attention à toi la prochaine fois. Malgré tout,
tu peux sortir de cette pièce.""")
        prendre_degats(game_state, 1)
        res = 2
    elif choix == "2":
        print("""
        Tu récupères la pièce de métal que tu avais vu auparavant sur le sol.
Tu t’approches de la porte, et tu espères que la porte va s’ouvrir. Tu attrapes la
poignée de la porte, en forçant un peu sur celle-ci, et tu réalises qu’elle était déjà
ouverte, donc tu as forcé pour rien. Plus de peur que de mal, tu peux sortir de cette
pièce.""")
        res = 2
    elif choix == "3" and game_state["competences"]["INTELLIGENCE"] == 3:
        print("""
        Tu observes la porte longuement, et tu réalises que celle-ci est
légèrement entrouverte. Tu penses d’abord essayer de simplement ouvrir la porte, et
si cette tâche s’avère plus compliquée que prévu, tu es persuadé(e) que forcer sur la
porte suffit pour l’ouvrir. Tu arrives devant la porte, tu tournes la poignée, et tu peux
sortir de la pièce.
Grâce à ton choix de compétence haute, qui est intelligence, tu as eu la possibilité
de simplement ouvrir la porte :)""")
        res = 2
    else:
        print("Choix invalide")
        res = 1

    return res