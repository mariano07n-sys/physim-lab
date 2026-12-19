#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 14.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent.

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. une octets_etat LINÉAIRE (16·n au lieu de 16·2**n) : les tests d'octets,
     de seuils, de doublement et d'échelle sautent — 5 échecs sur 6 — le
     message d'échec porte le mot « EXPONENTIELLE » ;
  B. un matvec CSR qui ignore la TRANCHE d'indptr (chaque ligne additionne
     TOUS les non-nuls : les vecteurs rendus sont identiques d'une ligne à
     l'autre) — les trois témoins sautent, 3 échecs sur 6 — le message
     d'échec porte le mot « CREUSE ».

Les ancres DÉTERMINISTES (entiers 2^N, comptes de non-nuls, ratios
arithmétiques, kron, porte, MPS) sont indépendantes de l'environnement ;
getsizeof n'est ancré que par la CONSTANCE de son entête (jamais la valeur :
56 dans le sandbox Pyodide, 112 en CPython local) et tracemalloc par la
STRUCTURE (pic ≥ données, décroissance) — ce selftest passe donc sous
CPython local comme sous Pyodide.

Usage : python3 tools/selftest_ch14.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[1]

FAUTIF_EXPONENTIELLE = """
def amplitudes(n):
    return 2 ** n

def octets_etat(n):
    # ← FAUTIF : une empreinte LINÉAIRE (16·n) au lieu de 16·2**n —
    #   elle ignore la croissance EXPONENTIELLE : 16·30 = 480 au lieu
    #   de 17179869184, tous les seuils et ratios tombent.
    return 16 * n

def depasse(n, gib):
    return octets_etat(n) > gib * 1073741824

def facteur_qubit(n):
    return amplitudes(n) / amplitudes(n - 1)
"""

FAUTIF_CREUSE = """
import numpy as np

def matvec(donnees, indices, indptr, v):
    # ← FAUTIF : la TRANCHE d'indptr est IGNORÉE — chaque ligne additionne
    #   TOUS les non-nuls (le vecteur rendu est identique d'une ligne à
    #   l'autre) : le format CSR est violé, les témoins tombent.
    out = np.zeros(len(v), dtype=np.float64)
    for i in range(len(v)):
        som = 0.0
        for p in range(len(donnees)):
            som += donnees[p] * v[indices[p]]
        out[i] = som
    return out

def nnz_csr(indptr):
    return int(indptr[-1])

def hamiltonien_liaison(d):
    donnees = []
    indices = []
    indptr = [0]
    for i in range(d):
        if i == 0:
            donnees += [2.0, 1.0]
            indices += [0, 1]
        elif i == d - 1:
            donnees += [1.0, 2.0]
            indices += [d - 2, d - 1]
        else:
            donnees += [1.0, 2.0, 1.0]
            indices += [i - 1, i, i + 1]
        indptr.append(len(donnees))
    return (np.array(donnees, dtype=np.float64),
            np.array(indices, dtype=np.int64),
            np.array(indptr, dtype=np.int64))

def ratio_dense_creuse(d):
    return float(d * d / (3 * d - 2))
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
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch14.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch14_{lec['id']}_ref.py"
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
            print(f"[ch14/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch14/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : octets_etat linéaire (16·n) — l'empreinte ignore
    # la croissance exponentielle, tous les seuils tombent.
    if not controler_negatif(
        FAUTIF_EXPONENTIELLE,
        RACINE / "content" / "lecons" / "ch14_l1_tests.py",
        "EXPONENTIELLE",
        "controle-negatif A (empreinte linéaire 16·n)",
    ):
        tout_ok = False

    # Contrôle négatif B : matvec CSR qui ignore la tranche d'indptr —
    # chaque ligne additionne TOUS les non-nuls, le format est violé.
    if not controler_negatif(
        FAUTIF_CREUSE,
        RACINE / "content" / "lecons" / "ch14_l3_tests.py",
        "CREUSE",
        "controle-negatif B (matvec sans tranche d'indptr)",
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 14 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
