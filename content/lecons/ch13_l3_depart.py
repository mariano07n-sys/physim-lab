import cProfile
import pstats


def profil(f):
    """Le VRAI profileur du bac-à-sable : cProfile.Profile() + enable()/f()/
    disable(), habillé en pstats.Stats — le bac-à-sable profile RÉELLEMENT
    (sonde exécutée avant rédaction : un témoin à 12 appels internes
    rapporte ncalls = 12 exactement).
    (Résultat attendu : un objet pstats.Stats.)
    """
    # TODO : pr = cProfile.Profile() ; pr.enable() ; f() ; pr.disable()
    #        return pstats.Stats(pr)
    ...


def ncalls_de(stats, nom):
    """La SOMME des nc des entrées dont le NOM de fonction == nom —
    chercher PAR NOM (3e élément de la clé), PAS par fichier : le code
    tourne sous <exec> dans le sandbox, sous <string> ailleurs. Une
    fonction appelée depuis DEUX endroits additionne ses compteurs
    (3 + 4 = 7).
    (Résultat attendu : un int.)
    """
    # TODO : total = 0
    #        for (fichier, ligne, fn), (cc, nc, tt, ct, cb) in
    #                stats.stats.items():
    #            if fn == nom:
    #                total += nc
    #        return total
    ...


# ---- témoins FOURNIS (ne pas modifier) : la zone de tests les profile ----
def inter():
    return 1


def boucle():
    for j in range(12):
        inter()


def milieu():
    for q in range(2):
        inter()


def externe():
    for j in range(3):
        milieu()


def a_trois():
    for j in range(3):
        inter()


def b_quatre():
    for j in range(4):
        inter()


def enveloppe():
    a_trois()
    b_quatre()


# Zone de tests locale : tu peux modifier et exécuter librement
st = profil(boucle)
print("témoin simple : ncalls inter =", ncalls_de(st, "inter"),
      "   (attendu : 12 — le COMPTE est exact)")
print("               ncalls boucle =", ncalls_de(st, "boucle"),
      "   (attendu : 1)")
st2 = profil(externe)
print("témoin imbriqué : inter =", ncalls_de(st2, "inter"),
      "milieu =", ncalls_de(st2, "milieu"), "externe =",
      ncalls_de(st2, "externe"), "   (attendu : 6 / 3 / 1 — l'arbre "
      "d'appels se lit du plus profond au plus haut)")
st4 = profil(enveloppe)
print("somme des doublons : ncalls inter =", ncalls_de(st4, "inter"),
      "   (attendu : 7 = 3+4 — la même fonction appelée de deux endroits)")
print("recherche d'un nom absent :", ncalls_de(profil(lambda: None), "absente"),
      "   (attendu : 0)")
st5 = profil(boucle)
for (fichier, ligne, nom), (cc, nc, tt, ct, cb) in st5.stats.items():
    print("  entrée", nom, ": nc =", nc, "tottime =", tt,
          "(cumtime =", ct, ") — les TEMPS changent à chaque exécution "
          "(bruités, jamais ancrés) : seul le COMPTEUR se recopie")
