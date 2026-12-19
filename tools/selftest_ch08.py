#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 8.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. un Hadamard SANS le facteur 1/√2 (matrice [[1, 1], [1, −1]] brute :
     non unitaire — le message d'échec porte le mot « UNITAIRE ») ;
  B. un dictionnaire du qubit observé ÉCRASÉ à la main (z incohérent avec
     P₀ = (1 + z)/2, mesure0 qui n'est pas le vecteur de base, arguments
     ignorés).

Usage : python3 tools/selftest_ch08.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

H_SANS_UNITAIRE = """
import numpy as np
import math

def hadamard():
    return np.array([[1, 1], [1, -1]], dtype=complex)   # ← le facteur 1/√2
    #   a SAUTÉ : la « porte » n'est plus UNITAIRE (H@H == 2·I)

def double_h(psi):
    H = hadamard()
    return H @ (H @ np.asarray(psi, dtype=complex))
"""

DICT_ECRASE = """
import math
import numpy as np

def qubit_observe(theta=math.pi / 3, phi=math.pi / 4):
    # ← dict ÉCRASÉ à la main : aucune chaîne etat_bloch → Born → Bloch.
    #   z (0.4) est incohérent avec P₀ = (1 + z)/2, mesure0 n'est pas le
    #   vecteur de base, et les arguments theta/phi sont IGNORÉS.
    return {
        "ket": np.array([0.8660254037844387 + 0j,
                         0.35355339059327373 + 0.3535533905932737j]),
        "p0": 0.7500000000000001,
        "p1": 0.24999999999999994,
        "x": 0.6123724356957945,
        "y": 0.6123724356957945,
        "z": 0.4,
        "norme": 1.0,
        "mesure0": np.array([0.8660254037844387 + 0j,
                             0.35355339059327373 + 0.3535533905932737j]),
        "mesure1": np.array([0.0 + 0j, 1.0 + 0j]),
    }
"""


def charger(p):
    return pathlib.Path(p).read_text(encoding="utf-8")


def executer(code, ns, nom_fichier):
    exec(compile(code, nom_fichier, "exec"), ns)


def rejouer(ref_code, ref_nom, harness_code, harness_nom):
    ns = {"__name__": "__main__"}
    executer(ref_code, ns, ref_nom)
    executer(harness_code, ns, harness_nom)
    return ns["resultats"]


def rapport(resultats, titre):
    echecs = [t for t in resultats if not t["ok"]]
    print(f"[{titre}] {len(resultats) - len(echecs)}/{len(resultats)} tests OK")
    for t in resultats:
        symbole = "✔" if t["ok"] else "✖"
        ligne = f"   {symbole} {t['nom']}"
        if not t["ok"] and t["message"]:
            ligne += "  → " + t["message"][:90]
        print(ligne)
    return not echecs


def chemin_produit(u):
    """Les chemins du JSON sont relatifs à app/ (browser). Pour les outils : depuis RACINE."""
    return RACINE / u.replace("../", "")


def controler_negatif(code_fautif, harnais_path, attendu, libelle):
    ns = {"__name__": "__main__"}
    try:
        executer(code_fautif, ns, libelle)
        executer(charger(harnais_path), ns, harnais_path.name)
    except Exception:
        traceback.print_exc()
        print(f"[{libelle}] ERREUR INTERNE — le contrôle négatif s'est arrêté anormalement")
        return False
    falaises = [t for t in ns["resultats"] if not t["ok"]]
    if not falaises:
        print(f"[{libelle}] ÉCHEC DU CONTROLE : la solution fautive n'a pas été détectée")
        return False
    msg = " ".join(t["message"] for t in falaises)
    if attendu not in msg:
        print(f"[{libelle}] message pédagogique manquant : " + repr(msg[:200]))
        return False
    print(f"[{libelle}] OK : {len(falaises)} échec(s) détecté(s), message « {attendu} » affiché.")
    return True


def main():
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch08.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch8_{lec['id']}_ref.py"
        harness_code = charger(chemin_produit(lec["harness"]))
        try:
            resultats = rejouer(
                charger(RACINE / nom_ref),
                nom_ref,
                harness_code,
                lec["harness"].split("/")[-1],
            )
        except Exception:
            traceback.print_exc()
            print(f"[ch8/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch8/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : un Hadamard SANS le facteur 1/√2 — non unitaire.
    if not controler_negatif(
        H_SANS_UNITAIRE,
        RACINE / "content" / "lecons" / "ch8_l4_tests.py",
        "UNITAIRE",
        "controle-negatif A (Hadamard sans le facteur 1/√2)",
    ):
        tout_ok = False

    # Contrôle négatif B : dict du qubit observé ÉCRASÉ à la main
    # (z incohérent avec P₀ = (1 + z)/2, mesure0 ≠ |0⟩, arguments ignorés).
    if not controler_negatif(
        DICT_ECRASE,
        RACINE / "content" / "lecons" / "ch8_defi_tests.py",
        "ÉCRASÉ",
        "controle-negatif B (dict du qubit ÉCRASÉ à la main)",
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 8 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
