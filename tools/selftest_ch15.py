#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 15.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent (38/38).

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. un gain_ops INVERSÉ (ops_bh / ops_direct) sur la leçon 1 : les tests
     de gain sautent et le message porte le mot « INVERSE » ;
  B. un critère Barnes-Hut non strict (s/d <= theta) sur la leçon 3 :
     le tie-test saute et le message porte le mot « THETA ».

Usage : python3 tools/selftest_ch15.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

RACINE = pathlib.Path(__file__).resolve().parents[1]

FAUTIF_INVERSE = """
def familles():
    return ("physique", "code", "performance", "honnetete")

def cahier_des_charges():
    return {
        "A": {"nom": "Barnes-Hut (N corps O(N log N))", "scores": {"physique": 3, "code": 3, "performance": 3, "honnetete": 3}},
        "B": {"nom": "Chaîne de spins TEBD", "scores": {"physique": 3, "code": 1, "performance": 3, "honnetete": 3}},
        "C": {"nom": "Intégrateur EDO raide", "scores": {"physique": 3, "code": 3, "performance": 1, "honnetete": 3}},
    }

def retenu(cahier):
    return ["A"]

def ops_direct(n):
    return n * (n - 1)

def gain_ops(n, ops_bh):
    # ← FAUTIF : gain inversé (ops_bh / ops_direct)
    return ops_bh / ops_direct(n)
"""

FAUTIF_THETA = """
import math

G = 1.0
EPS = 0.1

def force(nd, x, y, theta, ops):
    if nd["m"] == 0.0:
        return 0.0, 0.0
    if nd["pt"] is not None:
        px, py, pm = nd["pt"]
        dx, dy = px - x, py - y
        if dx == 0.0 and dy == 0.0:
            return 0.0, 0.0
        ops[0] += 1
        r2 = dx * dx + dy * dy + EPS * EPS
        t = math.sqrt(r2)
        f = G * pm / (r2 * t)
        return f * dx, f * dy
    dx, dy = nd["cx"] - x, nd["cy"] - y
    d2 = dx * dx + dy * dy
    d = math.sqrt(d2)
    # ← FAUTIF : critère non strict <= au lieu de <
    if d > 0.0 and nd["s"] / d <= theta:
        ops[0] += 1
        r2 = d2 + EPS * EPS
        t = math.sqrt(r2)
        f = G * nd["m"] / (r2 * t)
        return f * dx, f * dy
    fx = fy = 0.0
    for e in nd["enf"]:
        ax, ay = force(e, x, y, theta, ops)
        fx += ax
        fy += ay
    return fx, fy
"""


def charger(p):
    return pathlib.Path(p).read_text(encoding="utf-8")


def chemin_produit(spec_path):
    if spec_path.startswith("../"):
        spec_path = spec_path[3:]
    return RACINE / spec_path


def executer(code, ns, nom_fichier):
    exec(compile(code, nom_fichier, "exec"), ns)


def rejouer(ref_code, ref_nom, harness_code, harness_nom):
    ns = {"__name__": "__main__"}
    executer(ref_code, ns, ref_nom)
    executer(harness_code, ns, harness_nom)
    return ns["resultats"]


def rapport(resultats, titre):
    total = len(resultats)
    succes = sum(1 for r in resultats if r.get("ok"))
    if succes == total:
        print(f"[{titre}] OK ({succes}/{total} tests)")
        return True
    print(f"[{titre}] ÉCHEC ({succes}/{total} tests)")
    for r in resultats:
        if not r.get("ok"):
            print(f"  ✖ {r['nom']} : {r.get('message', '')}")
    return False


def controler_negatif(code_fautif, harness_path, attendu, libelle, ref_prealable=None):
    ns = {"__name__": "__main__"}
    if ref_prealable:
        executer(ref_prealable, ns, "ref_prealable.py")
    executer(code_fautif, ns, "fautif.py")
    harness_code = charger(harness_path)
    executer(harness_code, ns, harness_path.name)
    resultats = ns["resultats"]
    falaises = [t for t in resultats if not t["ok"]]
    if not falaises:
        print(f"[{libelle}] ÉCHEC : la faute n'a pas été détectée !")
        return False
    msg = " ".join(t["message"] for t in falaises)
    if attendu not in msg:
        print(f"[{libelle}] message pédagogique manquant : " + repr(msg[:200]))
        return False
    print(f"[{libelle}] OK : {len(falaises)} échec(s) détecté(s), message « {attendu} » affiché.")
    return True


def main():
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch15.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch15_{lec['id']}_ref.py"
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
            print(f"[ch15/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch15/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : gain_ops inversé (ops_bh / ops_direct)
    if not controler_negatif(
        FAUTIF_INVERSE,
        RACINE / "content" / "lecons" / "ch15_l1_tests.py",
        "INVERSE",
        "controle-negatif A (gain_ops inversé)",
    ):
        tout_ok = False

    # Contrôle négatif B : force au critère non strict (<= au lieu de <)
    ref_l3 = charger(RACINE / "tools" / "ref" / "ch15_l3_ref.py")
    if not controler_negatif(
        FAUTIF_THETA,
        RACINE / "content" / "lecons" / "ch15_l3_tests.py",
        "THETA",
        "controle-negatif B (critère force <= au lieu de <)",
        ref_prealable=ref_l3,
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 15 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
