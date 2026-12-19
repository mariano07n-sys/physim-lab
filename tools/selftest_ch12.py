#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 12.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. un estimateur π par rejet branché sur le flux LEGACY global
     (np.random.uniform sans objet, qui avance tout seul) : les ancres
     figées 3.1256 / 3.12 / 3.08 / 3.14178 sautent et deux appels « à la
     même graine » donnent des résultats différents (mesurés en
     calibration : 3.1424 vs 3.128) — 3 échecs sur 6 — le message d'échec
     porte le mot « REPRODUCTIBLE » ;
  B. un pas_ising qui flip chaque site à p = 0.5 SANS facteur de
     Boltzmann (ni ΔE, ni T) : le réseau perd tout ordre collectif,
     |m| ≈ 0.0390625 identique à T = 2 et T = 3 au lieu de la transition
     0.96875 / 0.1171875 — 4 échecs sur 6 — le message d'échec porte le
     mot « MAGNETISATION ».

Usage : python3 tools/selftest_ch12.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

FAUTIF_REPRODUCTIBLE = """
import numpy as np

def fabrique_generator(graine):
    return np.random.default_rng(graine)

def uniformes(rng, n):
    return rng.random(n)

def estime_pi_rejet(rng, n):
    # ← l'estimateur ignore le rng PASÉ en argument et puise dans le flux
    #   LEGACY global np.random.uniform (non semé, qui avance tout seul) :
    #   deux appels à la même « graine » donnent des résultats différents
    #   (calibration : 3.1424 vs 3.128) — les ancres figées sautent et le
    #   test REPRODUCTIBLE échoue.
    x = np.random.uniform(-1.0, 1.0, n)
    y = np.random.uniform(-1.0, 1.0, n)
    return 4.0 * int(((x * x + y * y) <= 1.0).sum()) / n

def freq_somme_des(rng, n):
    d1 = rng.integers(1, 7, size=n)
    d2 = rng.integers(1, 7, size=n)
    return d1 + d2
"""

FAUTIF_MAGNETISATION = """
import math
import numpy as np

def fabrique_generator(graine):
    return np.random.default_rng(graine)

def tc():
    return 2.0 / math.log(1.0 + math.sqrt(2.0))

def facteurs_boltzmann(T):
    return {4: math.exp(-4.0 / T), 8: math.exp(-8.0 / T)}

def voisinage(st, i, j):
    L = len(st)
    C = len(st[0])
    return (st[(i - 1) % L][j] + st[(i + 1) % L][j]
            + st[i][(j - 1) % C] + st[i][(j + 1) % C])

def pas_ising(st, T, rng):
    # ← le facteur de Boltzmann a SAUTÉ : chaque site flip à p = 0.5 sans
    #   regarder ΔE ni T — le réseau perd TOUT ordre collectif, |m| ≈
    #   0.0390625 identique à T = 2 et T = 3 au lieu de la transition
    #   ferromagnétique / paramagnétique.
    L = len(st)
    C = len(st[0])
    for i in range(L):
        row = st[i]
        for j in range(C):
            if rng.random() < 0.5:
                row[j] = -row[j]
    return st

def magnetisation(st):
    return abs(sum(sum(row) for row in st)) / float(len(st) * len(st[0]))

def simule_ising(l, T, rng, sweeps):
    st = [[1] * l for _ in range(l)]
    mags = []
    for _ in range(sweeps):
        pas_ising(st, T, rng)
        mags.append(magnetisation(st))
    return st, mags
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
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch12.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch12_{lec['id']}_ref.py"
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
            print(f"[ch12/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch12/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : estimateur π par rejet branché sur le flux
    # LEGACY global (np.random.uniform sans objet) — les ancres figées
    # sautent, deux appels « à la même graine » divergent.
    if not controler_negatif(
        FAUTIF_REPRODUCTIBLE,
        RACINE / "content" / "lecons" / "ch12_l1_tests.py",
        "REPRODUCTIBLE",
        "controle-negatif A (estimateur sur le flux legacy non semé)",
    ):
        tout_ok = False

    # Contrôle négatif B : pas_ising qui flip à p = 0.5 sans facteur de
    # Boltzmann — aucun ordre collectif, |m| identique à T = 2 et T = 3.
    if not controler_negatif(
        FAUTIF_MAGNETISATION,
        RACINE / "content" / "lecons" / "ch12_l5_tests.py",
        "MAGNETISATION",
        "controle-negatif B (pas_ising sans facteur de Boltzmann)",
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 12 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
