#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 13.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. un chrono_complet SANS préchauffage (seulement `reps` appels, tous
     mesurés) : le compteur d'appels tombe à reps au lieu de reps+1 —
     1 échec sur 6 — le message d'échec porte le mot « PRÉCHAUFFAGE » ;
  B. un partage qui casse le CONTRAT (tailles = n//k pour tous : le reste
     n % k est PERDU) : recollé(partagé(xs, k)) != xs, la somme des
     tailles vaut 96 au lieu de 100 — 4 échecs sur 6 — le message d'échec
     porte le mot « CONTRAT ».

Usage : python3 tools/selftest_ch13.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

FAUTIF_PRECHAUFFAGE = """
import time

def fps_de(ms):
    return 1000.0 / ms

def mediane(xs):
    t = sorted(xs)
    return t[len(t) // 2]

def chrono_complet(f, reps=3):
    # ← l'appel de PRÉCHAUFFAGE a sauté : seulement `reps` appels, tous
    #   mesurés — la première exécution (imports, caches,
    #   interprétation) est comptée avec les autres et le compteur
    #   d'appels tombe à reps au lieu de reps+1.
    mesures = []
    for _ in range(reps):
        t0 = time.perf_counter()
        f()
        mesures.append(time.perf_counter() - t0)
    med = mediane(mesures)
    return {"mesures": mesures, "min": min(mesures), "mediane": med,
            "fps": fps_de(med)}
"""

FAUTIF_CONTRAT = """
def partage(xs, k):
    # ← le CONTRAT est cassé : tailles = n//k pour TOUS les morceaux —
    #   le reste n % k est PERDU (recollé(partagé(xs, k)) != xs, la somme
    #   des tailles vaut 96 au lieu de 100 pour 100/8).
    n = len(xs)
    base = n // k
    morceaux = []
    p = 0
    for c in range(k):
        morceaux.append(xs[p:p + base])
        p += base
    return morceaux

def recolle(morceaux):
    out = []
    for morceau in morceaux:
        out.extend(morceau)
    return out

def compte_seuil_par_morceaux(xs, seuil, k):
    total = 0
    for morceau in partage(xs, k):
        for v in morceau:
            if v > seuil:
                total += 1
    return total

def temps_parallele(t_seq, k, surcout):
    return t_seq / k + surcout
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
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch13.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch13_{lec['id']}_ref.py"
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
            print(f"[ch13/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch13/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : chrono_complet sans préchauffage — la première
    # exécution (imports, caches) est comptée avec les autres, le compteur
    # d'appels tombe à reps au lieu de reps+1.
    if not controler_negatif(
        FAUTIF_PRECHAUFFAGE,
        RACINE / "content" / "lecons" / "ch13_l1_tests.py",
        "PRÉCHAUFFAGE",
        "controle-negatif A (chrono sans l'appel de préchauffage)",
    ):
        tout_ok = False

    # Contrôle négatif B : partage qui casse le contrat — le reste n % k
    # est perdu, recollé(partagé(xs, k)) != xs.
    if not controler_negatif(
        FAUTIF_CONTRAT,
        RACINE / "content" / "lecons" / "ch13_l5_tests.py",
        "CONTRAT",
        "controle-negatif B (partage qui perd le reste)",
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 13 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
