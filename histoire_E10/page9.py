## Porte de la Force

from ASCII.ascii_arene_du_j import ascii_arene_du_j
from ASCII.ascii_j import ascii_j
from OUTILS.combat import combat
def page9(game_state: dict) -> int:
    res : int = -2

    ascii_arene_du_j()

    print("""Tu as confiance en ta force, tu décides donc d’emprunter la première porte. Tu es
désormais dans une énorme salle, qui ressemble à une arène de combat de
gladiateurs. Les gradins sont vides, et l’arène aussi d’ailleurs, il semble que tu sois
seul(e). Tu t’avances alors jusqu’au milieu de cette arène, tu restes stoïque, tu restes
là à observer les alentours. L’immensité de ce lieu te fait te sentir mal, tu te sens
moins confiant(e) qu’auparavant. Tu prends une grande respiration, et tu essayes de
prendre sur toi, ce n’est pas le moment de douter. Au même moment, tu entends un
gros bruit provenant de ta droite. Tu te tournes machinalement pour faire face à la
provenance de la source du bruit, il semble que tu n’es pas seul(e) finalement.
Devant toi apparaît un Ghast, un monstre hostile, géant, blanc, qui possède neuf
tentacules. Tu avais déjà entendu parler de cette entité, mais tu étais persuadé(e)
qu’elle n’existait pas, tu es choqué(e). Le géant t’observe, peu surpris de ta
présence. “Ah enfin de la compagnie, ça fait des années que personne n’est jamais
passé par ici, je commençais à sérieusement m’ennuyer...”. Tu ne réponds rien, il
continue. “Je suis le Big J, et tout ce dont tu as besoin de savoir c’est que tu n’as
pas d’autre choix que de me tuer si tu espères sortir d’ici, et sache que personne ne
m’a jamais vaincu”.""")
    ascii_j()

    combat_gagne : bool = combat(game_state, {"nom":"Le J", "pv":20, "defense":0, "attaque":3, "mult attaque puissante" : 1.5, "chance attaque puissante": .5})

    if combat_gagne:
        print("Tu terrasses enfin le J")
        res = 12
    else:
        print("T'es mort, fallait faire des meilleurs choix gamin")
        res = -1


    return res