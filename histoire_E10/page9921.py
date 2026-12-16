from OUTILS.combat import combat
from ASCII.ascii_939 import ascii_939
def page9921(game_state: dict) -> int:
    res : int = -2


    print("Tu dois aller de l’autre côté voir ce qui s’y cache. Tu avances sur le pont, tu n’es pas rassuré(e) car celui-ci peut clairement lâcher à tout moment. Tu arrives enfin sain(e) et sauf/ve au bout du chemin, et tu peux enfin discerner l’entité que tu avais vu juste avant. La voix humaine s'éteint brusquement, remplacée par un raclement de griffes sur le sol. Dans l’ombre se dresse une bête quadrupède d’un rouge vif écorché, à la peau translucide et dépourvu d’yeux. Sa tête allongée s’ouvre sur une mâchoire remplie de crocs acérés, prête à bondir au moindre bruit. Tu as fais trop de bruit lorsque tu te déplaçais sur le pont, tu ne peux donc pas fuir. Tu vas te battre avec le monstre, et tu dois le vaincre si tu souhaite retrouver ta liberté.")

    ascii_939()

    combat_gagne: bool = combat(game_state, {"nom": " SCP-939", "pv": 25, "defense": 0, "attaque": 2, "chance attaque puissante": 0.4, "mult attaque puissante": 4})
    
    if combat_gagne:
        res = 9923
    else:
        res = -1

    return res