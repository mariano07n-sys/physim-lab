#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 11.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. une Hadamard SANS le facteur de la racine carrée 1/√2 (H = [[1, 1],
     [1, −1]]) : H|0⟩ = (1, 1) au lieu de (s, s), norme(H|0⟩) =
     1.4142135623730951 = √2, H@H = 2·I (max|−I| = 1.0), H@X@H = 2·Z,
     H|−⟩ = (0, 1.4142135623730951) et la convention vaut 1.0 —
     6 échecs sur 6 — le message d'échec porte le mot « RACINE » ;
  B. une règle de Born SANS la partie imaginaire (P = re² seul) :
     INVISIBLE sur les scénarios réels de la leçon (les amplitudes de
     P(|+⟩), Z|+⟩ et HZH|0⟩ sont réelles), démasquée par les miroirs
     complexes — S|+⟩ paraît CHANGER les probabilités (0.5000000000000001,
     0.0 au lieu de (0.5000000000000001, 0.5000000000000001)), Y|0⟩ donne
     P(1) = 0.0 au lieu de 1.0 et (0.6, 0.8i) donne P(1) = 0.36 au lieu de
     0.6400000000000001 — 3 échecs sur 6 — le message d'échec porte le
     mot « IMAGINAIRE ».

Usage : python3 tools/selftest_ch11.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

H_SANS_RACINE = """
import numpy as np

def norme(psi):
    return float(np.sqrt(psi[0].real ** 2 + psi[0].imag ** 2
                         + psi[1].real ** 2 + psi[1].imag ** 2))

def porte_X():
    return np.array([[0, 1], [1, 0]], dtype=complex)

def porte_Z():
    return np.array([[1, 0], [0, -1]], dtype=complex)

def unitaire(M):
    e0 = np.array([1.0, 0.0], dtype=complex)
    e1 = np.array([0.0, 1.0], dtype=complex)
    return bool(abs(norme(M @ e0) - 1.0) <= 1e-12
                and abs(norme(M @ e1) - 1.0) <= 1e-12)

def porte_H():
    # ← le facteur de la RACINE CARREE 1/√2 a SAUTÉ : H = [[1, 1], [1, −1]]
    #   au lieu de [[s, s], [s, −s]] avec s = np.sqrt(0.5) :
    #   H|0⟩ = (1, 1), norme(H|0⟩) = √2 = 1.4142135623730951, H@H = 2·I,
    #   H@X@H = 2·Z, H|−⟩ = (0, √2), convention 1.0.
    return np.array([[1, 1], [1, -1]], dtype=complex)
"""

BORN_SANS_IMAGINAIRE = """
import numpy as np

def norme(psi):
    return float(np.sqrt(psi[0].real ** 2 + psi[0].imag ** 2
                         + psi[1].real ** 2 + psi[1].imag ** 2))

def porte_X():
    return np.array([[0, 1], [1, 0]], dtype=complex)

def porte_Z():
    return np.array([[1, 0], [0, -1]], dtype=complex)

def porte_H():
    s = np.sqrt(0.5)
    return np.array([[s, s], [s, -s]], dtype=complex)

def probs(psi):
    # ← la partie IMAGINAIRE a SAUTÉ de la règle de Born :
    #   P = re² seul au lieu de re² + im² — INVISIBLE sur les amplitudes
    #   réelles (|+⟩, Z|+⟩, HZH|0⟩), démasqué par les miroirs complexes :
    #   S|+⟩ paraît changer les probs (0.5000000000000001, 0.0),
    #   Y|0⟩ = i|1⟩ donne P(1) = 0.0 au lieu de 1.0,
    #   (0.6, 0.8i) donne P(1) = 0.36 au lieu de 0.6400000000000001.
    return np.array([psi[0].real ** 2, psi[1].real ** 2])

def porte_S():
    return np.array([[1, 0], [0, 1j]], dtype=complex)

def porte_Y():
    return np.array([[0, -1j], [1j, 0]], dtype=complex)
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
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch11.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch11_{lec['id']}_ref.py"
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
            print(f"[ch11/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch11/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : Hadamard SANS le facteur de la racine carrée
    # 1/√2 (H = [[1, 1], [1, −1]]) — H@H = 2·I, ‖H|0⟩‖ = √2, |+⟩ faux.
    if not controler_negatif(
        H_SANS_RACINE,
        RACINE / "content" / "lecons" / "ch11_l2_tests.py",
        "RACINE",
        "controle-negatif A (Hadamard sans le facteur de la racine)",
    ):
        tout_ok = False

    # Contrôle négatif B : règle de Born SANS la partie imaginaire
    # (P = re² seul) — invisible sur les amplitudes réelles, démasquée
    # par les miroirs complexes (S|+⟩, Y|0⟩, (0.6, 0.8i)).
    if not controler_negatif(
        BORN_SANS_IMAGINAIRE,
        RACINE / "content" / "lecons" / "ch11_l3_tests.py",
        "IMAGINAIRE",
        "controle-negatif B (règle de Born sans la partie imaginaire)",
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 11 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
