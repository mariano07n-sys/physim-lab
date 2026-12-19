# --- Suite de validation Ch.14/défi « Le rapport d'empreinte complet » ---
import sys

import numpy as np

resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Recopie les briques des leçons 1-5 et définis `def "
              "rapport(n=14, chi=8, gib=8)` : la suite ne peut pas "
              "s'exécuter.")
_msg_structure = ("Le rapport est UN dict de DIX clés exactement "
                  "{\"amplitudes\", \"octets\", \"depasse\", \"nnz_base\", "
                  "\"nnz_hamil\", \"bonds_max\", \"parametres_mps\", "
                  "\"gain\", \"entete\", \"facteur_qubit\"} — toutes "
                  "présentes, aucune None ; types : amplitudes / octets / "
                  "nnz_base / nnz_hamil / bonds_max / parametres_mps / "
                  "entete int, depasse bool, gain float, facteur_qubit "
                  "float. Une clé manquante ou une valeur None casse le "
                  "rapport entier.")
_msg_mur = ("Le mur chiffré (défaut n = 14) : amplitudes == 16384 == "
            "2**14, octets == 262144 == 16·16384, depasse is False "
            "(256 Kio << 8 Gio) et facteur_qubit == 2.0 (le doublement "
            "EXACT niveau modèle) — le mur EXPONENTIEL tient en deux "
            "entiers et un bool.")
_msg_construction = ("Le creux chiffré : nnz_base == 1 (l'état de base a "
                     "UN non-nul — PAR CONSTRUCTION : nnz(etat_base(12), "
                     "1e-12) == 1) et nnz_hamil == 49150 == 3·2**14 − 2 "
                     "(PAR FORMULE — et le harnais la VÉRIFIE par "
                     "construction : nnz_csr(hamiltonien_liaison(16384)"
                     "[2]) == 49150). La FORMULE JOINT la construction à "
                     "d ≤ 16384 ; à n = 30, RIEN n'est construit (16·2**30 "
                     "octets : refus) — les formules seules.")
_msg_reseau = ("Le réseau chiffré : bonds_max == 8 == min(2**7, 8), "
               "parametres_mps == 1188 et gain == 13.79124579124579 == "
               "16384/1188 — l'MPS à χ = 8 tient en 1188 paramètres "
               "contre 16384 amplitudes denses.")
_msg_constante = ("La mesure honnête : entete == entete_octets(1024) "
                  "(la MÊME constante locale que le harnais — elle vaut "
                  "56 dans ce bac-à-sable, SONDE — sa VALEUR dépend de "
                  "l'environnement : 112 en CPython local), elle est >= 0 "
                  "et identique aux autres tailles (entete_octets(1) == "
                  "entete_octets(65536) == entete). La CONSTANCE est le "
                  "contrat, jamais la valeur absolue.")
_msg_miroir10 = ("Le miroir n = 10 : amplitudes == 1024, octets == 16384, "
                 "depasse is False, nnz_hamil == 3070 == 3·1024−2, "
                 "parametres_mps == 676, gain == 1.514792899408284, "
                 "bonds_max == 8, nnz_base == 1 — le rapport répond au "
                 "curseur n.")
_msg_miroir30 = ("Le miroir n = 30 : amplitudes == 1073741824, octets == "
                 "17179869184 (16 Gio), depasse is True, nnz_hamil == "
                 "3221225470 == 3·2**30 − 2 (FORMULE SEULE — rien n'est "
                 "construit), parametres_mps == 3236, gain == "
                 "331811.4412855377 — le mur à 16 Gio, l'MPS à 3236 "
                 "paramètres : l'échelle du chapitre.")
_msg_curseurs = ("Les curseurs χ et gib : rapport(chi=16) → bonds_max == "
                 "16 et parametres_mps == 3748 (> 1188 à χ = 8 : plus "
                 "d'intrication stockée = plus de paramètres) et gain == "
                 "4.371398078975454 ; rapport(gib=16, n=30) → depasse is "
                 "False alors que rapport(n=30)[""depasse""] is True — "
                 "le SEUIL monte avec la machine.")

try:
    d = rapport()
    _chk("structure : EXACTEMENT les 10 clés, types int/bool/float",
         set(d.keys()) == {"amplitudes", "octets", "depasse", "nnz_base",
                           "nnz_hamil", "bonds_max", "parametres_mps",
                           "gain", "entete", "facteur_qubit"}
         and all(d[k] is not None for k in d)
         and type(d["amplitudes"]) is int and type(d["octets"]) is int
         and type(d["nnz_base"]) is int and type(d["nnz_hamil"]) is int
         and type(d["bonds_max"]) is int
         and type(d["parametres_mps"]) is int and type(d["entete"]) is int
         and type(d["depasse"]) is bool and type(d["gain"]) is float
         and type(d["facteur_qubit"]) is float, _msg_structure)

    _chk("le mur chiffré : 16384 amplitudes, 262144 octets, False, "
         "facteur 2.0",
         d["amplitudes"] == 16384 and d["octets"] == 262144
         and d["depasse"] is False and d["facteur_qubit"] == 2.0
         and d["octets"] == 16 * d["amplitudes"], _msg_mur)

    _chk("le creux chiffré : nnz_base 1, nnz_hamil 49150 — formule joint "
         "la construction",
         d["nnz_base"] == 1 and d["nnz_hamil"] == 49150 == 3 * 2 ** 14 - 2
         and nnz(etat_base(12), 1e-12) == 1
         and nnz_csr(hamiltonien_liaison(16384)[2]) == d["nnz_hamil"],
         _msg_construction)

    _chk("le réseau chiffré : bonds_max 8, params 1188, gain "
         "13.79124579124579",
         d["bonds_max"] == 8 == min(2 ** 7, 8)
         and d["parametres_mps"] == 1188
         and abs(d["gain"] - 13.79124579124579) <= 1e-12
         and abs(d["gain"] - 16384 / 1188) <= 1e-12, _msg_reseau)

    _chk("la mesure honnête : entete == la constante locale du harnais, "
         "≥ 0, identique aux petites et grandes tailles",
         d["entete"] == entete_octets(1024) and d["entete"] >= 0
         and entete_octets(1) == d["entete"]
         and entete_octets(65536) == d["entete"], _msg_constante)

    d10 = rapport(n=10)
    _chk("le miroir n = 10 : 1024 / 16384 / False / 3070 / 676 / "
         "1.514792899408284",
         d10["amplitudes"] == 1024 and d10["octets"] == 16384
         and d10["depasse"] is False and d10["nnz_hamil"] == 3070
         and d10["parametres_mps"] == 676
         and abs(d10["gain"] - 1.514792899408284) <= 1e-12
         and d10["bonds_max"] == 8 and d10["nnz_base"] == 1, _msg_miroir10)

    d30 = rapport(n=30)
    _chk("le miroir n = 30 : 1073741824 / 17179869184 / True / "
         "3221225470 / 3236 / 331811.4412855377 — formule seule",
         d30["amplitudes"] == 1073741824 and d30["octets"] == 17179869184
         and d30["depasse"] is True and d30["nnz_hamil"] == 3221225470
         and d30["parametres_mps"] == 3236
         and abs(d30["gain"] - 331811.4412855377) <= 1e-9, _msg_miroir30)

    d16 = rapport(chi=16)
    dgib = rapport(gib=16, n=30)
    _chk("les curseurs χ et gib : (16, 3748, 4.371398078975454) et "
         "depasse False à gib = 16",
         d16["bonds_max"] == 16 and d16["parametres_mps"] == 3748
         and abs(d16["gain"] - 4.371398078975454) <= 1e-12
         and d16["parametres_mps"] > d["parametres_mps"]
         and dgib["depasse"] is False and d30["depasse"] is True,
         _msg_curseurs)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
