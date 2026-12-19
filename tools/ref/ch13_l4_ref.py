# Référence Ch.13/L4 — solution parfaite
import cProfile
import pstats


def amdahl(p, s):
    """La loi d'Amdahl : S = 1/((1−p) + p/s) — ×100 sur 95 % du code ne
    donne que 16.806722689075617. amdahl(0.0, 4) = 1.0 pile : rien à
    paralléliser, aucun gain. Respectez l'ORDRE : (1.0 − p) d'abord,
    p/s ensuite, SOMME au dénominateur."""
    return 1.0 / ((1.0 - p) + p / s)


def plafond_amdahl(p):
    """Le plafond 1/(1−p) — un MUR flottant : plafond_amdahl(0.95) =
    19.999999999999982, PAS 20.0, parce que 1.0 − 0.95 = 0.050000000000000044
    en flottant. Ne RONDISSEZ jamais : le « 20.0 » de la règle à calcul
    est un mensonge que la mesure refuse."""
    return 1.0 / (1.0 - p)


def profil(f):
    """À RECOPIER depuis la leçon 3 (inchangé) : cProfile enable/disable
    + pstats.Stats."""
    pr = cProfile.Profile()
    pr.enable()
    f()
    pr.disable()
    return pstats.Stats(pr)


def ncalls_de(stats, nom):
    """À RECOPIER depuis la leçon 3 (inchangé) : la SOMME des nc par NOM
    de fonction (agnostique du fichier)."""
    total = 0
    for (fichier, ligne, fn), (cc, nc, tt, ct, cb) in stats.stats.items():
        if fn == nom:
            total += nc
    return total


def f_carre(x):
    """La fonction de dispatch : le générique l'appelle à CHAQUE
    itération (n appels), la spécialisée ne l'appelle JAMAIS (0)."""
    return x * x


def integrale_generic(f, n):
    """La version GÉNÉRIQUE : l'intégrale au point milieu de f sur [0, 1]
    avec n sous-intervalles — chaque itération passe par le DISPATCH
    f(x) : n appels nommés que le profil compte un à un."""
    a, b = 0.0, 1.0
    dx = (b - a) / n
    s = 0.0
    for k in range(n):
        x = a + (k + 0.5) * dx
        s += f(x) * dx
    return s


def integrale_specialisee(n):
    """La version SPÉCIALISÉE : le même corps, avec x·x CODÉ EN LIGNE —
    zéro appel de fonction, zéro dispatch. Même résultat AU BIT
    (0.33333333250000036) : la spécialisation du JIT en mécanique, n
    appels de dispatch contre zéro."""
    a, b = 0.0, 1.0
    dx = (b - a) / n
    s = 0.0
    for k in range(n):
        x = a + (k + 0.5) * dx
        s += x * x * dx
    return s
