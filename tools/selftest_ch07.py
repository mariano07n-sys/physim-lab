#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 7.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. un pas_rk4 à UNE SEULE pente (Euler déguisé) sur la leçon 2
     (pendule double : les équations et l'énergie restent justes) ;
  B. un dictionnaire de l'espace des phases cousu main (aucun intégrateur,
     et la jumelle partage l'énergie de la principale) sur le mini-défi.

Usage : python3 tools/selftest_ch07.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

PENTE_FIGEE = """
import numpy as np
import math

def pas_rk4(f, t, y, dt):
    return y + dt * f(t, y)        # ← UNE SEULE PENTE : Euler déguisé en RK4

def f_double(t, y):
    th1, th2, w1, w2 = y[0], y[1], y[2], y[3]
    d = th1 - th2
    den = 3.0 - math.cos(2.0 * d)
    a1 = (-3.0 * math.sin(th1) - math.sin(th1 - 2.0 * th2)
          - 2.0 * math.sin(d) * (w2 * w2 + w1 * w1 * math.cos(d))) / den
    a2 = (2.0 * math.sin(d) * (2.0 * w1 * w1 + 2.0 * math.cos(th1)
          + w2 * w2 * math.cos(d))) / den
    return np.array([w1, w2, a1, a2])

def double_pas(y, dt):
    return pas_rk4(f_double, 0.0, np.asarray(y, dtype=float), dt)

def energie_double(y):
    th1, th2, w1, w2 = [float(v) for v in y]
    return (w1 * w1 + 0.5 * w2 * w2 + w1 * w2 * math.cos(th1 - th2)
            - 2.0 * math.cos(th1) - math.cos(th2))
"""

DICT_COUSU = """
import numpy as np

def espace_phases(dt=0.002, n=4000):
    # ← dictionnaire cousu main : aucune série n'a tourné, et la jumelle
    #   partage L'ÉNERGIE de la principale (E0jumelle = E0)
    e0 = 2.472945798592662
    return {
        "fin": [2.7999999959120134, 2.199998386380836, -4.088346712333044e-06, -0.0016136191838009642],
        "jumelle_fin": [2.800000005912035, 2.1999983863808183, -4.0883250287755536e-06, -0.0016136192017202615],
        "E0": e0,
        "Efin": e0,
        "E0jumelle": e0,
        "Efinjumelle": 2.4729458052857027,
        "distance": 2.109340417107988e-06,
        "ratio": 210.9340417107988,
        "lyapunov": 0.6689431857599928,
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
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch07.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch7_{lec['id']}_ref.py"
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
            print(f"[ch7/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch7/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : un pas RK4 figé à une seule pente (Euler déguisé),
    # muni des BONNES équations et de la BONNE énergie du pendule double.
    if not controler_negatif(
        PENTE_FIGEE,
        RACINE / "content" / "lecons" / "ch7_l2_tests.py",
        "PENTES",
        "controle-negatif A (pas figé à une seule pente)",
    ):
        tout_ok = False

    # Contrôle négatif B : dictionnaire de l'espace des phases cousu main
    # (aucun intégrateur, jumelle fusionnée à l'énergie de la principale).
    if not controler_negatif(
        DICT_COUSU,
        RACINE / "content" / "lecons" / "ch7_defi_tests.py",
        "ORACLE",
        "controle-negatif B (dictionnaire cousu main)",
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 7 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
