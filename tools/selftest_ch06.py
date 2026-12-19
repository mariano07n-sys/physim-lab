#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 6.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. un RK4 truqué qui se réduit en réalité à un Euler (une seule pente)
     sur la leçon 1 ;
  B. un dictionnaire de duel cousu main (toutes les valeurs à 1.0, aucun
     intégrateur) sur le mini-défi.

Usage : python3 tools/selftest_ch06.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

SINGLE_PENTE = """
import numpy as np

def pas_rk4(f, t, y, dt):
    return y + dt * f(t, y)        # ← UNE SEULE PENTE : Euler déguisé en RK4

def f_decroissance(t, y):
    return -y

def f_temps(t, y):
    return t

def f_osc(t, y):
    return np.array([y[1], -y[0]])
"""

DICT_COUSU = """
def duel_energie(dt=0.25, n=50):
    # ← dictionnaire cousu main : aucun intégrateur n'a tourné
    return {"euler_x": 1.0, "sympl_x": 1.0, "rk4_x": 1.0,
            "euler_E": 1.0, "sympl_E": 1.0, "rk4_E": 1.0}

resultat = duel_energie()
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
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch06.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch6_{lec['id']}_ref.py"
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
            print(f"[ch6/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch6/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : un RK4 truqué qui se réduit à Euler (une seule pente).
    if not controler_negatif(
        SINGLE_PENTE,
        RACINE / "content" / "lecons" / "ch6_l1_tests.py",
        "PENTES",
        "controle-negatif A (RK4 truqué à une seule pente)",
    ):
        tout_ok = False

    # Contrôle négatif B : dictionnaire de duel cousu main (hors ORACLE).
    if not controler_negatif(
        DICT_COUSU,
        RACINE / "content" / "lecons" / "ch6_defi_tests.py",
        "ORACLE",
        "controle-negatif B (dictionnaire cousu main)",
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 6 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
