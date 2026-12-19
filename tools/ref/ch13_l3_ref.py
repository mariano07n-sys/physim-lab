# Référence Ch.13/L3 — solution parfaite
import cProfile
import pstats


def profil(f):
    """Le VRAI profileur du bac-à-sable : cProfile.Profile() + enable()/
    disable() habillé en pstats.Stats — la sonde exécutée avant rédaction
    confirme qu'un témoin à 12 appels internes rapporte ncalls = 12
    exactement : le compteur est la partie DÉTERMINISTE du profil."""
    pr = cProfile.Profile()
    pr.enable()
    f()
    pr.disable()
    return pstats.Stats(pr)


def ncalls_de(stats, nom):
    """La SOMME des nc des entrées dont le NOM de fonction == nom —
    agnostique du fichier (<exec> dans le sandbox, <string> ailleurs) :
    une fonction appelée depuis DEUX endroits additionne ses compteurs
    (3 + 4 = 7). On ne lit JAMAIS les temps ici : ils sont bruités."""
    total = 0
    for (fichier, ligne, fn), (cc, nc, tt, ct, cb) in stats.stats.items():
        if fn == nom:
            total += nc
    return total
