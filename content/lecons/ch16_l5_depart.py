# Ch. 16 / Leçon 5 — La boussole du capstone
#
# La synthèse : quel problème appelle quelle méthode, et combien de pas
# stables coûte chaque famille d'intégrateur sur y' = −λy, T fixé.
import math

Z_RK4 = 2.785293563405282


def z_limite(methode):
    """Frontière de stabilité sur l'axe réel : 2.0 (explicite),
    Z_RK4 = 2.785293563405282 (rk4), None (implicite, inconditionnel) ;
    sinon ValueError.
    (Résultat attendu : un float ou None.)
    """
    # TODO
    ...


def pas_min(methode, lam, T):
    """Nombre minimal de pas stables pour [0, T] : max(1, ceil(λ·T / z_limite)) ;
    implicite → 1. Ancres : (50, 1) → 25 / 18 / 1 ; (100, 2) → 100 / 72 / 1 ;
    (5, 1) → 3 / 2 / 1 ; (2, 1) → 1 / 1 / 1 (bord z = 2 PILE).
    (Résultat attendu : un int ≥ 1.)
    """
    # TODO
    ...


def cout_stable(methode, lam, T):
    """Coût stable = pas_min × coût par pas (1, 4, 2).
    Ancres (50, 1) : 25 / 72 / 2 ; (100, 2) : 100 / 288 / 2.
    (Résultat attendu : un int.)
    """
    # TODO
    ...


def guide():
    """La boussole du capstone : dict probleme → {'methode', 'chapitre'} :
    raide → implicite (16), n_corps → barneshut (15),
    etat_quantique_grand → mps (14), edp → differences_finies (9),
    stochastique → monte_carlo (12), integrale_lisse → rk4 (6).
    (Résultat attendu : un dict de 6 clés.)
    """
    # TODO
    ...


def choisir(probleme):
    """Copie du conseil pour un problème (KeyError si inconnu).
    Ancre : choisir('raide') == {'methode': 'implicite', 'chapitre': 16}.
    (Résultat attendu : un dict.)
    """
    # TODO
    ...


# Zone de tests locale : tu peux modifier et exécuter librement
for lam, T in ((50, 1), (100, 2), (5, 1), (2, 1)):
    print("λ, T =", lam, T, [(m, pas_min(m, lam, T), cout_stable(m, lam, T))
                             for m in ("explicite", "rk4", "implicite")])
print("boussole :", guide())
print("choix raide :", choisir("raide"))
