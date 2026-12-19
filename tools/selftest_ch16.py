#!/usr/bin/env python3
"""Outil de vérification hors navigateur des suites du Chapitre 16.

Pour chaque leçon du chapitre (et le mini-défi) :
  1. il charge la solution de référence (« l'étudiant parfait ») ;
  2. il exécute la suite de validation du même répertoire `content/lecons/` ;
  3. il exige que TOUS les tests passent (38/38).

Puis il rejoue deux solutions volontairement fautives pour prouver que les
suites réagissent avec un message pédagogique exploitable :
  A. une stabilité stricte (< 1.0 au lieu de <= 1.0) sur la leçon 3 :
     le bord z = 2.0 saute et le message porte le mot « STABLE » ;
  B. une entropie en logarithme décimal (log10 au lieu de ln) sur la leçon 2 :
     S(0.4) et S(π/4) sautent et le message porte le mot « ENTROPIE ».

Usage : python3 tools/selftest_ch16.py   (code de retour 0 = tout passe)
"""
import json
import pathlib
import sys
import traceback

RACINE = pathlib.Path(__file__).resolve().parents[1]

FAUTIF_STABLE = """
# ← FAUTIF : bord de stabilité exclu (< 1.0 au lieu de <= 1.0)
def stable(methode, z):
    return abs(facteur(methode, z)) < 1.0
"""

FAUTIF_ENTROPIE = """
import math

# ← FAUTIF : logarithme décimal au lieu du logarithme népérien
def entropie_tebd(theta):
    re, im = etat_plus()
    re, im = appliquer_zz(re, im, theta)
    rho = rho_a(re, im)
    l1, l2 = eigenvalues_rho(rho)
    s = 0.0
    for l in (l1, l2):
        if l > 0.0:
            s -= l * math.log10(l)
    return s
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
    contenu = json.loads(charger(RACINE / "content" / "lecons_ch16.json"))
    lecons = contenu["lecons"] + [contenu["minidefi"]]

    tout_ok = True
    for lec in lecons:
        nom_ref = f"tools/ref/ch16_{lec['id']}_ref.py"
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
            print(f"[ch16/{lec['id']}] ERREUR INTERNE de la suite de tests")
            tout_ok = False
            continue
        if not rapport(resultats, "ch16/" + lec["id"] + " · " + lec["titre"]):
            tout_ok = False

    # Contrôle négatif A : bord de stabilité exclu sur la leçon 3
    ref_l3 = charger(RACINE / "tools" / "ref" / "ch16_l3_ref.py")
    if not controler_negatif(
        FAUTIF_STABLE,
        RACINE / "content" / "lecons" / "ch16_l3_tests.py",
        "STABLE",
        "controle-negatif A (stabilité < 1.0 au lieu de <= 1.0)",
        ref_prealable=ref_l3,
    ):
        tout_ok = False

    # Contrôle négatif B : entropie en log10 sur la leçon 2
    ref_l2 = charger(RACINE / "tools" / "ref" / "ch16_l2_ref.py")
    if not controler_negatif(
        FAUTIF_ENTROPIE,
        RACINE / "content" / "lecons" / "ch16_l2_tests.py",
        "ENTROPIE",
        "controle-negatif B (entropie en log10 au lieu de ln)",
        ref_prealable=ref_l2,
    ):
        tout_ok = False

    if tout_ok:
        print("\nRÉSULTAT : toutes les suites du Chapitre 16 réagissent conformément à la spec.")
        return 0
    print("\nRÉSULTAT : ÉCHEC — voir les sections marquées ✖.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
