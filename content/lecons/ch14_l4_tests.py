# --- Suite de validation Ch.14/L4 « Les réseaux de tenseurs » ---
resultats = []

def _chk(nom, cond, message=""):
    resultats.append({"nom": nom, "ok": bool(cond), "message": "" if cond else message})

_msg_undef = ("Définis `def bonds_exact(n, chi)`, `def parametres_mps(n, "
              "chi)`, `def parametres_naifs(n, chi)` et `def gain(n, "
              "chi)` : la suite ne peut pas s'exécuter.")
_msg_sym = ("Le planning de bonds d'un MPS chaîne ouverte : bond_i = "
            "min(2**i, 2**(n−i), χ) pour i ∈ 1..n−1 — il MONTE (2, 4, "
            "8…), PLAFONNE, et redescend SYMÉTRIQUEMENT : bonds(4, 8) = "
            "[2, 4, 2], bonds(10, 8) = [2, 4, 8, 8, 8, 8, 8, 4, 2], "
            "bonds(20, 8) = [2, 4] + [8]·15 + [4, 2] (n−1 bonds : 29 à "
            "n = 30). Un planning qui ne revient pas à 2 ou dont la "
            "longueur ≠ n−1 n'est pas un MPS chaîne ouverte.")
_msg_plafond = ("Le plafond du planning est min(2**(n//2), χ) : 4 à (4, "
                "8) (min(4, 8)), 8 à (10, 8) (min(32, 8)), 8 à (30, 8) "
                "et 16 à (14, 16) (min(128, 16)) — χ borne le degré "
                "d'intrication stocké par bond.")
_msg_entree = ("Le compte de paramètres : Σ pré·2·b — pré = bond "
               "d'ENTRÉE, 1 pour le premier site puis le bond précédent : "
               "parametres_mps(4, 8) == 36 == 1·2·2 + 2·2·4 + 4·2·2. Un "
               "compte qui démarre avec pré = χ ou qui oublie le facteur "
               "2 (la dimension physique) rate les témoins.")
_msg_naif = ("Le rival naïf : n·2·χ² (un tenseur DENSE par site) — "
             "1280 à (10, 8) contre 676 pour l'MPS, 3840 à (30, 8) "
             "contre 3236 ; les comptes exacts : params(10, 8) == 676, "
             "params(20, 8) == 1956, params(30, 8) == 3236 — l'MPS bat "
             "le dense par site dès que les bonds plafonnent.")
_msg_honnete = ("Le gain honnête : 2**n / params — FLOTTANT : gain(4, 8) "
                "== 0.4444444444444444 < 1 (l'MPS PAIE l'entête de "
                "structure à petit n : 36 paramètres contre 16 "
                "amplitudes), puis s'envole : 1.514792899408284 à n = "
                "10, 536.0817995910021 à n = 20, 331811.4412855377 à n "
                "= 30 — l'exponentiel s'effondre face au polynôme "
                "n·χ². Prétendre un gain dès n = 4 serait un mensonge "
                "chiffré.")
_msg_defi = ("Le CAS DÉFAUT du défi déjà cohérent ici : params(14, 8) == "
             "1188, bonds(14, 8) == [2, 4] + [8]·9 + [4, 2] avec max 8, "
             "et gain(14, 8) == 16384/1188 == 13.79124579124579 — le "
             "rapport du défi chaînera ces mêmes briques.")

try:
    _chk("le planning symétrique : [2, 4, 2] / [2, 4, 8×5, 4, 2] / "
         "[2, 4] + [8]·15 + [4, 2], len 29 à n = 30",
         bonds_exact(4, 8) == [2, 4, 2]
         and bonds_exact(10, 8) == [2, 4, 8, 8, 8, 8, 8, 4, 2]
         and bonds_exact(20, 8) == [2, 4] + [8] * 15 + [4, 2]
         and len(bonds_exact(30, 8)) == 29, _msg_sym)

    _chk("le plafond : 4 / 8 / 8 / 16 == min(2**(n//2), χ)",
         max(bonds_exact(4, 8)) == 4 == min(2 ** 2, 8)
         and max(bonds_exact(10, 8)) == 8 == min(2 ** 5, 8)
         and max(bonds_exact(30, 8)) == 8
         and max(bonds_exact(14, 16)) == 16, _msg_plafond)

    _chk("le compte 36 : 1·2·2 + 2·2·4 + 4·2·2 — le bond d'ENTRÉE est 1",
         parametres_mps(4, 8) == 36
         and parametres_mps(4, 8) == 1 * 2 * 2 + 2 * 2 * 4 + 4 * 2 * 2,
         _msg_entree)

    _chk("le compte à grande échelle : 676 / 1956 / 3236, naïfs 1280 / 3840",
         parametres_mps(10, 8) == 676
         and parametres_naifs(10, 8) == 1280
         and parametres_mps(20, 8) == 1956
         and parametres_mps(30, 8) == 3236
         and parametres_naifs(30, 8) == 3840, _msg_naif)

    _chk("le gain honnête : 0.4444444444444444 < 1, 1.514792899408284, "
         "536.0817995910021, 331811.4412855377",
         abs(gain(4, 8) - 0.4444444444444444) <= 1e-12 and gain(4, 8) < 1.0
         and abs(gain(10, 8) - 1.514792899408284) <= 1e-12
         and abs(gain(20, 8) - 536.0817995910021) <= 1e-9
         and abs(gain(30, 8) - 331811.4412855377) <= 1e-9, _msg_honnete)

    _chk("la cohérence défi : params(14, 8) == 1188, bonds [2, 4] + "
         "[8]·9 + [4, 2], gain == 16384/1188",
         parametres_mps(14, 8) == 1188
         and bonds_exact(14, 8) == [2, 4] + [8] * 9 + [4, 2]
         and max(bonds_exact(14, 8)) == 8
         and abs(gain(14, 8) - 16384 / 1188) <= 1e-12, _msg_defi)
except NameError:
    _chk("exécution de la suite", False, _msg_undef)
