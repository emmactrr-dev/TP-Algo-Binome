from OUTILS.divers import ajouter_tension
def page2300(game_state : dict) -> int: # début chasse
    res : int = -2

    print("")

    print("""Tu poursuis ton chemin, tu traverses la pièce vitrée, et tu passes la porte de sortie.
Tu fais désormais face à des escaliers tournants, et tu n’as pas d’autres choix que
de monter. Tu montes un nombre incalculable de marches, et une fois arrivé(e) en
haut de ces escaliers, tu n’as pas d'autre choix que de t’arrêter un peu au vu de ta

fatigue. Tu te retrouves encore une fois devant une porte, et tu décides de prendre
appui contre celle-ci, avant de poursuivre ta mission. Lorsque tu ouvres la porte, tu
entres dans un couloir plutôt creepy : très sombre, froid, et avec des flaques d’eau
au sol. Tu sens ta tension augmenter en étant ici. Tu as encore une fois, plusieurs
possibilités de direction : soit continuer le chemin mené par le couloir, soit aller dans
la salle à ta droite, soit dans celle à ta gauche. Tu n’as même pas le temps de
réfléchir à ton choix, que soudain tu entends un bruit, comme une voix distante, qui
provient de la porte de droite. Tu ne sais pas trop où aller, il n’y a aucune indication.
Ou décides-tu d’aller ?""")



    choix : str = input("COULOIR / GAUCHE / DROITE").upper()

    if choix == "COULOIR":
        print("""Tu préfères continuer sur ta lancée, et tu suis le chemin formé
par le couloir. Tu sens tout de même que tu es stressé, mais ce sentiment se dissipe
au fur et à mesure que tu t’éloignes dans le couloir.""")
        ajouter_tension(game_state, -1)
        res = 2303
    elif choix == "GAUCHE":
        print("""Tu décides d’ignorer le bruit que tu viens d’entendre et tu pars
donc à ta gauche. Tu entres dans une nouvelle pièce, qui ressemble à une vieille
salle de bain, plutôt sale. Tu te sens toujours aussi mal à l’aise, sans savoir
pourquoi.""")
        ajouter_tension(game_state, 1) 
        res = 2301
    elif choix == "DROITE":
        print("""Tu choisis d’aller vers la source du bruit, et tu passes donc la
porte qui est à ta droite. Tu entres alors dans une énorme pièce sombre, L’air sentait
le bois humide et la poussière. Tu sens ta tension et ta peur augmenter
irrationnellement.""")
        ajouter_tension(game_state, 4)
        res = 2302
    else:
        print("Choix invalide!")
        ajouter_tension(game_state, 1)
        res = 2300
    return res



#Couloir : -1
#Piece : +2
#Chercher la piece +1 . +2 . +3
