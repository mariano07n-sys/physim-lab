#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 1.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue la leçon 1 avec une solution volontairement fautive
(`norme` qui renvoie len(v)) pour prouver que la suite réagit avec
un message pédagogique.

Usage : python3 tools/selftest_ch01.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

NORME_FAUSSE = """
import numpy as np
def norme(v):
    return len(v)               # volontairement fautive
def produit_scalaire(u, v):
    return float((np.asarray(u) * np.asarray(v)).sum())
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


def main():
    contenu = json.loads(charger(RACINE / "content" / "lecons.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/{lec['id']}_ref.py"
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
            print(f"[{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Test négatif : solution fautive de L1 — la suite doit produire AU MOINS
    # un échec, accompagné d'un message pédagogique exploitable.
    ns = {"__name__": "__main__"}
    executer(NORME_FAUSSE, ns, "norme_faussee")
    executer(charger(RACINE / "content" / "lecons" / "l1_tests.py"), ns, "l1_tests.py")
    falaises = [t for t in ns["resultats"] if not t["ok"]]
    if not falaises:
        print("[controle-negatif] ÉCHEC DU CONTROLE : la solution fautive n'a pas été détectée")
        tout_ok = False
    else:
        msg = " ".join(t["message"] for t in falaises)
        if not msg or "NOMBRE de composantes" not in msg:
            print("[controle-negatif] message pédagogique manquant : " + repr(msg[:200]))
            tout_ok = False
        else:
            print(f"[controle-negatif] OK : {len(falaises)} échec(s) détecté(s), "
                  "message spécifique `len(v)` affiché.")

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 1 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
