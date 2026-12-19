#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 2.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. « la dérivée avant » (au lieu du centré) sur la leçon 1 ;
  B. un dictionnaire `meilleur` issu d'un calcul défaillant sur le défi.

Usage : python3 tools/selftest_ch02.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

DERIVEE_AVANT = """
import numpy as np
def derivee_num(f, x, h):
    return (f(x + h) - f(x)) / h      # volontairement fautive : schéma AVANT
"""

DEFAUT_DEFI = """
meilleur = {"n_min": 10, "n_etoile": 0, "erreur_min": 0.123}   # volontairement faux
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
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch02.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch2_{lec['id']}_ref.py"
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
            print(f"[ch2/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch2/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : schéma AVANT au lieu du schéma centré (leçon 1).
    if not controler_negatif(
        DERIVEE_AVANT,
        RACINE / "content" / "lecons" / "ch2_l1_tests.py",
        "centré",
        "controle-negatif A (derivee avant)",
    ):
        tout_ok = False

    # Contrôle négatif B : dictionnaire « meilleur » issu d'un calcul défaillant.
    if not controler_negatif(
        DEFAUT_DEFI,
        RACINE / "content" / "lecons" / "ch2_defi_tests.py",
        "plancher",
        "controle-negatif B (defi faux)",
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 2 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
