from ASCII.ascii_paysage import ascii_paysage
def page5(game_state: dict) -> int: ## BOSS DE FIN
    res : int = -2

    print("")


    print("""Tu prends le temps d’observer les alentours. A travers les fenêtres, tu vois
l’extérieur, il fait clair et il y a du soleil, mais autour de ce grand donjon dont tu es
maintenu prisonnier, rien. Uniquement de grandes falaises couvertes d’herbe, tu
prends soudain conscience de ta solitude.""")

    ascii_paysage()

    print("""Tu suggères d’en casser une et d’essayer de sortir dehors, mais lorsque tu
t’approche de l’une d’elles, tu réalises que tu te trouves BEAUCOUP trop loin du sol,
et que si tu sautes, c’est la mort assurée.""")

    choix : str = input("Sauter? [Y/N] > ").upper()

    if choix == "Y":
        res = 23

    elif choix == "N":
        res = 22

    return res

