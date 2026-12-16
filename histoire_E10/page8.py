from ASCII.ascii_cour import ascii_cour
def page8(game_state: dict) -> int:
    res : int = -2
    
    print("")

    print("""Tu te glisses alors dans la trappe, et tu te sens tomber jusqu’à atterrir dans une
minuscule cour. Les murs de béton qui encadrent l’espace sont immenses, et
entièrement couverts de fil électriques, il est donc impossible pour toi d’escalader et
de passer par-dessus les murs.""") 
    
    ascii_cour()

    print("""Tu vois que l’un des murs possède une fenêtre, et
en t'approchant, tu peux voir qu’elle est entrouverte. Tu passes ta main sous celle-ci
pour essayer de l’ouvrir en grand, et tu y arrives. Tu passes alors par la fenêtre, tu
n’as pas vraiment le choix, si tu veux espérer te sortir de ce manoir.""")

    res = 2301

    return res