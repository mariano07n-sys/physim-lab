import cProfile
import math
import numpy as np
import pstats


# ---- briques à RECOPIER depuis les leçons 1-3 (inchangées) ----
def profil(f):
    """À RECOPIER depuis la leçon 3 (inchangé) : cProfile enable/disable
    + pstats.Stats."""
    ...


def ncalls_de(stats, nom):
    """À RECOPIER depuis la leçon 3 (inchangé) : la SOMME des nc par NOM."""
    ...


def f_carre(x):
    """FOURNIE : la fonction de dispatch — le générique l'appelle à
    CHAQUE itération (n appels comptés par le profil), la spécialisée ne
    l'appelle JAMAIS (0)."""
    return x * x


def integrale_generic(f, n):
    """FOURNIE : la version GÉNÉRIQUE — intégrale au point milieu de f
    sur [0, 1], chaque itération passe par le DISPATCH f(x)."""
    a, b = 0.0, 1.0
    dx = (b - a) / n
    s = 0.0
    for k in range(n):
        x = a + (k + 0.5) * dx
        s += f(x) * dx
    return s


# ---- les trois fonctions à implémenter ----
def amdahl(p, s):
    """La loi d'Amdahl : S = 1/((1−p) + p/s) — respectez l'ORDRE :
    (1.0 − p) d'abord, p/s ensuite, SOMME au dénominateur. Ancres :
    amdahl(0.95, 100) = 16.806722689075617, amdahl(0.95, 10) =
    6.896551724137929, amdahl(0.0, 4) = 1.0 pile.
    (Résultat attendu : un float.)
    """
    # TODO : return 1.0 / ((1.0 - p) + p / s)
    ...


def plafond_amdahl(p):
    """Le plafond 1/(1−p) — un MUR flottant : NE RONDISSEZ pas.
    Ancres : plafond_amdahl(0.95) = 19.999999999999982 (PAS 20.0, parce
    que 1.0 − 0.95 = 0.050000000000000044), plafond_amdahl(0.5) = 2.0
    pile, plafond_amdahl(0.99) = 99.99999999999991.
    (Résultat attendu : un float.)
    """
    # TODO : return 1.0 / (1.0 - p)
    ...


def integrale_specialisee(n):
    """La version SPÉCIALISÉE : COPIEZ le corps d'integrale_generic et
    remplacez f(x) par x·x CODÉ EN LIGNE (zéro appel de fonction, zéro
    dispatch). Même résultat AU BIT : 0.33333333250000036.
    (Résultat attendu : un float.)
    """
    # TODO : a, b = 0.0, 1.0
    #        dx = (b - a) / n
    #        s = 0.0
    #        for k in range(n):
    #            x = a + (k + 0.5) * dx
    #            s += x * x * dx
    #        return s
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
print("amdahl(0.95, 100) :", amdahl(0.95, 100),
      "   (attendu : 16.806722689075617 — ×100 sur 95 % du code)")
print("amdahl(0.95, 10) :", amdahl(0.95, 10), "   (attendu : 6.896551724137929)")
print("amdahl(0.0, 4) :", amdahl(0.0, 4), "   (attendu : 1.0 pile — rien à "
      "paralléliser)")
print("plafond_amdahl(0.95) :", plafond_amdahl(0.95),
      "   (attendu : 19.999999999999982 — le PIÈGE du 1−0.95 flottant, "
      "PAS 20.0)")
print("1.0 - 0.95 vaut :", 1.0 - 0.95,
      "   (attendu : 0.050000000000000044 — la trace du mur flottant)")
ig = integrale_generic(f_carre, 10000)
isv = integrale_specialisee(10000)
print("générique :", ig, "· spécialisée :", isv,
      "   (attendu : 0.33333333250000036 des deux, identiques au bit :",
      ig == isv, ")")
stg = profil(lambda: integrale_generic(f_carre, 10000))
sts = profil(lambda: integrale_specialisee(10000))
print("ncalls f_carre sous le générique :", ncalls_de(stg, "f_carre"),
      "   (attendu : 10000 — n appels de dispatch)")
print("ncalls f_carre sous la spécialisée :", ncalls_de(sts, "f_carre"),
      "   (attendu : 0 — zéro dispatch : la mécanique du JIT)")
