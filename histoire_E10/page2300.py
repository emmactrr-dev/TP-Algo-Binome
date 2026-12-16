def page2300(game_state : dict) -> int: # début chasse
    res : int = -2

    print("")

    print("""Tu as encore une fois, plusieurs
possibilités de direction : soit continuer le chemin mené par le couloir, soit aller dans
la salle à ta droite, soit dans celle à ta gauche. Tu n’as même pas le temps de
réfléchir à ton choix, que soudain tu entends un bruit, comme une voix distante, qui
provient de la porte de droite. Tu ne sais pas trop où aller, il n’y a aucune indication.
Ou décides-tu d’aller ?""")


    print("1- COULOIR . 2- GAUCHE . 3- DROITE")

    choix : str = input("> ").upper()

    if choix == "1":
        print("""Tu préfères continuer sur ta lancée, et tu suis le chemin formé
par le couloir. Tu sens tout de même que tu es stressé, mais ce sentiment se dissipe
au fur et à mesure que tu t’éloignes dans le couloir.""")
        res = 2303
    elif choix == "2":
        print("""Tu décides d’ignorer le bruit que tu viens d’entendre et tu pars
donc à ta gauche. Tu entres dans une nouvelle pièce, qui ressemble à une vieille
salle de bain, plutôt sale. Tu te sens toujours aussi mal à l’aise, sans savoir
pourquoi.""")
        res = 2301
    elif choix == "3":
        print("""Tu choisis d’aller vers la source du bruit, et tu passes donc la
porte qui est à ta droite. Tu entres alors dans une énorme pièce sombre, L’air sentait
le bois humide et la poussière. Tu sens ta tension et ta peur augmenter
irrationnellement.""")
        res = 2302
    else:
        print("Choix invalide!")
        res = 2300
    return res



#Couloir : -1
#Piece : +2
#Chercher la piece +1 . +2 . +3
