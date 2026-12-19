# --- Suite de validation Ch.14/L5 « Le moniteur : mesurer l'empreinte » ---
import sys
import tracemalloc

import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def poids_modele(k)`, `def octets_tableau(k)`, "
              "`def entete_octets(k)` et `def ratio_mesure(nq)` : la "
              "suite ne peut pas s'exécuter.")
_msg_modele = ("Le modèle : poids_modele(k) = 16·k — complex128 = 2 × "
               "float64 = 16 octets, et nbytes le confirme AU BIT : "
               "np.zeros(1024, dtype=np.complex128).nbytes == 16384 == "
               "poids_modele(1024), poids_modele(65536) == 1048576, "
               "np.dtype(np.complex128).itemsize == 16. Le modèle est la "
               "partie EXACTE de l'empreinte.")
_msg_reel = ("La mesure RÉELLE : octets_tableau(k) = "
             "int(sys.getsizeof(np.zeros(k, np.complex128))) — un INT qui "
             "vaut au moins le poids (l'objet réel embarque une entête "
             "d'allocation) : octets_tableau(1024) >= 16384, "
             "octets_tableau(1) >= 16, octets_tableau(65536) >= 1048576. "
             "Un getsizeof d'une LISTE Python (ou un int tout court) ne "
             "mesure pas le tableau NumPy.")
_msg_constante = ("L'entête est CONSTANTE à toutes les tailles : "
                  "entete_octets(k) == entete_octets(1024) pour k ∈ {1, "
                  "2, 10, 1024, 4096, 65536} (elle vaut 56 dans ce "
                  "bac-à-sable — SONDE — mais sa VALEUR dépend de "
                  "l'environnement : 112 en CPython local — on teste la "
                  "CONSTANCE, jamais la valeur). Si ton entête varie "
                  "entre les tailles, tu mesures autre chose que "
                  "l'allocation du tableau.")
_msg_mesure = ("Le ratio mesuré d'un doublement : ratio_mesure(nq) = "
               "octets_tableau(2**(nq+1))/octets_tableau(2**nq) — la "
               "mesure tombe SOUS 2.0 (l'entête mange le doublement aux "
               "petites tailles) et croît vers 2 : 1.99 < ratio_mesure(10) "
               "< 2.0 et ratio_mesure(10) < ratio_mesure(20) < 2.0. Les "
               "valeurs absolues ne sont JAMAIS ancrées : elles dépendent "
               "de l'environnement, les BORNES sont le contrat.")
_msg_exactement = ("Le MODÈLE double EXACTEMENT : "
                   "octets_etat(11)/octets_etat(10) == 2.0 pile (les "
                   "16·2**n sont des multiples exacts), "
                   "octets_etat(21)/octets_etat(20) == 2.0 et "
                   "poids_modele(2048)/poids_modele(1024) == 2.0 — la "
                   "mesure, elle, n'y arrive pas tout à fait : c'est "
                   "justement ce que le moniteur du labo affiche.")
_msg_pic = ("tracemalloc suit le PIC : start() → base = get_traced_memory() "
            "→ a = np.zeros(4096, complex128) → apres = get_traced_memory() "
            "→ del a → relache = get_traced_memory() → stop() : le PIC "
            "doit dépasser la taille des données (apres[1] − base[1] >= "
            "16·4096 == 65536) et le courant RETOMBER après del "
            "(relache[0] < apres[0]) — structure seule : les VALEURS "
            "(base, pic, courant) dépendent de l'allocateur, jamais "
            "ancrées.")

try:
    _chk("le modèle exact : 16384 == nbytes, 1048576, itemsize 16",
         poids_modele(1024) == 16384
         and poids_modele(1024) == int(np.zeros(1024,
                                                dtype=np.complex128).nbytes)
         and poids_modele(65536) == 1048576
         and np.dtype(np.complex128).itemsize == 16, _msg_modele)

    _chk("la vraie mesure : getsizeof >= poids, int",
         octets_tableau(1024) >= poids_modele(1024)
         and octets_tableau(1) >= 16
         and octets_tableau(65536) >= poids_modele(65536)
         and type(octets_tableau(10)) is int, _msg_reel)

    e = entete_octets(1024)
    _chk("l'entête constante : la MÊME à k ∈ {1, 2, 10, 1024, 4096, 65536}",
         e >= 0
         and entete_octets(1) == e and entete_octets(2) == e
         and entete_octets(10) == e and entete_octets(4096) == e
         and entete_octets(65536) == e, _msg_constante)

    r10 = ratio_mesure(10)
    r20 = ratio_mesure(20)
    _chk("le ratio sous 2.0 : 1.99 < r10 < 2.0, r10 < r20 < 2.0",
         1.99 < r10 < 2.0 and r10 < r20 < 2.0, _msg_mesure)

    _chk("le modèle double pile : 2.0 exact aux n = 11, 21 et en poids",
         (16 * 2 ** 11) / (16 * 2 ** 10) == 2.0
         and (16 * 2 ** 21) / (16 * 2 ** 20) == 2.0
         and poids_modele(2048) / poids_modele(1024) == 2.0,
         _msg_exactement)

    tracemalloc.start()
    base = tracemalloc.get_traced_memory()
    a = np.zeros(4096, dtype=np.complex128)
    apres = tracemalloc.get_traced_memory()
    del a
    relache = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    _chk("le pic suivi : pic ≥ 16·4096, décroissance après del",
         apres[1] - base[1] >= 16 * 4096 and relache[0] < apres[0],
         _msg_pic)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
