from OUTILS.divers import wordle
from ASCII.ascii_wordle import ascii_wordle
## Porte de l'Intelligence

def page11(game_state: dict) -> int:
    res : int = -2

    print("")

    essais_max : int = 8 + game_state["competences"]["INTELLIGENCE"]

    ascii_wordle()

    print("""Tu as confiance en ton intelligence, tu décides donc d’emprunter la troisième porte.
Tu es désormais dans une salle très moderne comparée à toutes celles que tu as
traversées précédemment. Tu peux voir un vidéoprojecteur avec un grand écran sur
le mur face à toi pour voir l’image, et au milieu, un fauteuil un peu poussiéreux. Un
son retentit : tu entends une voix robotique parler, le son provient d’une enceinte
placée juste derrière toi, elle te dit : “Allez vous asseoir, l’épreuve va commencer”. Tu
obéis machinalement à la voix, et tu pars t’asseoir. Le vidéoprojecteur se met en
marche, et tu attends. Tu te sens mal à l’aise, et toute cette technologie te perturbe.
Un mot s’affiche sur l’écran : “WORDLE”. La voix se remet à parler : “Voici votre
nouvelle épreuve, elle s’inspire fortement du jeu Wordle, votre objectif est simple : tu
as""", essais_max, """essais pour trouver un mot de cinq lettres, et vous aurez des indications pour
vous aider. Si une lettre est rouge c’est qu’elle n’est pas dans le mot cherché, si une
lettre est orange, c’est qu’elle est contenue dans le mot, mais qu’elle n’est pas à la
bonne place, et enfin si la lettre est verte, c’est qu’elle est contenue dans le mot et
qu’elle est bien placée. Bonne chance.”""")

    gagne : bool = wordle(game_state, essais_max)

    if gagne:
        res = 12
    else:
        res = -1

    return res