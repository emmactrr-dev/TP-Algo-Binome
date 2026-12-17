## Porte de la Chance
from ASCII.ascii_arene_des import ascii_arene_des
from OUTILS.combat import partie_des
def page10(game_state: dict) -> int:
    res : int = -2

    print("")

    ascii_arene_des()

    print("""Tu as confiance en ta chance, tu décides donc d’emprunter la seconde porte. Tu es
désormais dans un minuscule jardin, qui contient uniquement une table et une
chaise. La pelouse qui constitue le sol est couverte de fleurs. Il fait nuit, et le lieu est
éclairé par une petite lampe de bureau. Tu t’assois sur la chaise, et tu remarques
que sur la table, il y a des dés et un verre. On dirait qu’un jeu se prépare.
Brusquement une entité apparaît devant toi, un énorme nuage blanc de fumée se
trouve devant toi, et bizarrement, celui-ci te parle. “Bonjour à toi cher visiteur/chère
visiteuse, j’espère que tu es prêt(e) pour cette petite épreuve qui t’attend. Je ne suis
pas comme les autres occupants de ces lieux, ils ne pensent tous qu’à blesser ou
même à tuer, mais personnellement je veux tester ta façon d’être, pas juste ta force.
Pour que tu puisses passer à la suite de ton histoire, il va falloir que tu me battes à
mon jeu préféré. Si jamais tu gagnes, je respecterais ton courage et je te laisserais
partir, car si tu arrives à me prouver que tu es suffisamment malin/maligne, je
considérerais alors que tu es digne de retrouver ta liberté. Mais par contre si tu
perds, ne t’attends pas à ressortir d’ici intact. Commençons alors cette partie ;)""")


    print("Devine si la somme des dès est pair ou impaire")
    jeu_gagne : bool = partie_des(game_state)

    if jeu_gagne:
        res = 12
    else:
        print("")
        print("Tu te sens te faire posséder et ton corps marche sans ton contrôle, jusqu'au ravin de serpent, ou tu meurs.")
        res = -1

    return res
